# MY MODS: not part of Save Garage by NotHGM. Character glitches (experimental, not tested on a PS5).
"""Character glitches (My Mods): put any look kit on Lucia or Jason, and swap the model the player loads in as.

LOOK KITS
  Each character's look records (PlayerAppearance 9653b39d / PlayerSavedOutfits, the character's entry, SavedOutfits,
  every record that is not a saved-outfit slot) list IncludedKits {KitName, StateName}: hair style, hair colour,
  tattoos, piercings, garments. 'add' puts a kit at StateName BASE into every one of those records (the game keeps
  the same kits in each of them, see storyhair.py); 'drop' takes kits with that KitName out of them. Nothing checks
  that the kit is the character's own: Jason's tattoos on Lucia, other characters' hair models, two hair styles at
  once. The game may drop or swap a kit it doesn't like on load (npcgarments.SWAPPED_LOOKS), or the look may glitch.

MODEL SWAP
  PlayerPed section e528fe31 holds the ped model the save was made as ($0x4e97df33, joaat 'player_lucia' or
  'player_jason', unsigned). 'model' replaces that one number, nothing else (ScriptInitialSpawn's
  LastPlayerCharacter and every other table stay as they are). Like the RDR2 editors' character swap; whether the
  game spawns that model, ignores it or refuses the save is untested.

EDIT {'lucia': {'add': [hex], 'drop': [hex]}, 'jason': {...}, 'model': hex}
"""
import json
import re

import featurelib as fl
import player as P
import storyhair as H

FEATURE = 'mmchar'
LOOKS, K_OUTFITS, K_SAVED, K_KITS = P.LOOKS, P.K_OUTFITS, P.K_SAVED, P.K_KITS
BASE = P.KIT_BASE
PED, K_MODEL = 0xe528fe31, '$0x4e97df33'
WHO = ('lucia', 'jason')
HEX = re.compile(r'(?:0x)?([0-9a-fA-F]{8})')
KIT_TXT = '{"$0x65121749":{"$data":"0x%08x"},"$0x3eaddcd7":{"$data":"0x%08x"}}'
MODELS = (('player_lucia', 'Lucia'), ('player_jason', 'Jason'), ('player_story000_00', 'player_story000_00 (guess)'),
          ('player_story000_01', 'player_story000_01 (guess)'), ('cs_andy', 'Andy'), ('cs_valentina', 'Valentina'),
          ('cs_vicki', 'Vicki'), ('cs_bret_vogel', 'Bret Vogel'))


def _hex(x):
    m = HEX.fullmatch(str(x or '').strip())
    if not m:
        raise fl.FeatureError('bad_request', 'not a hash: %r' % x)
    return int(m.group(1), 16)


def name(h):
    try:
        import items
        e = items.ITEMS.get(h)
    except Exception:
        e = None
    n = H.name(h)
    if not n:
        try:
            import gamenames
            n = gamenames.text(h)
        except Exception:
            n = None
    if not n and e:
        n = e.get('t') or e.get('n')
    if not n:
        try:
            import gamewardrobeitems
            v = gamewardrobeitems.NOT_OFFERED.get('%08x' % h)
            n = v[0] if v and v[0] and v[0] != 'None' else None
        except Exception:
            n = None
    if not n:
        try:
            import garmentnames
            n = garmentnames.label(h)
        except Exception:
            n = None
    return n


def _entry(t, who):
    s, _ = fl.walk(t, fl.CODE, fl.key(LOOKS), K_OUTFITS)
    for a, _ in fl.elements(t, s):
        if t[a] != ord('{'):
            continue
        m = {k: (vs, ve) for k, vs, ve in fl.members(t, a)}
        if '$key' in m and t[slice(*m['$key'])] == b'"0x%08x"' % P.OUTFIT_KEY[who]:
            return m
    raise fl.FeatureError('entry_missing', who)


def _records(t, who):
    """[(record slot, kits array start, kits array end, [KitName ints], [kit texts])] of the character's looks."""
    m = _entry(t, who)
    out = []
    for ra, _ in fl.elements(t, m[K_SAVED][0]):
        if t[ra] != ord('{'):
            continue
        rm = {k: (vs, ve) for k, vs, ve in fl.members(t, ra)}
        key = re.fullmatch(rb'"0x([0-9a-f]{8})"', t[slice(*rm.get('$key', (0, 0)))])
        if not key or K_KITS not in rm or t[rm[K_KITS][0]] != ord('['):
            continue
        slot = int(key.group(1), 16)
        if slot in H.OUTFIT_SLOTS:
            continue
        a, z = rm[K_KITS]
        texts, names = [], []
        for ka, kz in fl.elements(t, a):
            texts.append(bytes(t[ka:kz]))
            n = H.KIT_NAME.search(t, ka, kz)
            names.append(int(n.group(1), 16) if n else None)
        out.append((slot, a, z, names, texts))
    return out


def _model(t):
    s, _ = fl.walk(t, fl.CODE, fl.key(PED))
    vs, ve = fl.member(t, s, K_MODEL)
    return vs, ve, int(t[vs:ve])


def read(b):
    sv = fl.Save(b)
    t = sv.text(LOOKS)
    out = {'characters': {}, 'models': [{'id': '%08x' % fl.joaat(n), 'name': lbl, 'model': n} for n, lbl in MODELS]}
    for who in WHO:
        try:
            recs = _records(t, who)
        except (fl.FeatureError, ValueError, IndexError, KeyError) as e:
            out['characters'][who] = {'error': str(e)}
            continue
        base = next((r for r in recs if r[0] == H.BASE_RECORD), recs[0] if recs else None)
        kits = [{'id': '%08x' % h, 'name': name(h)} for h in (base[3] if base else []) if h is not None]
        out['characters'][who] = {'records': len(recs), 'kits': kits}
    try:
        _, _, mv = _model(sv.text(PED))
        out['model'] = '%08x' % (mv & 0xffffffff)
        out['modelName'] = next((lbl for n, lbl in MODELS if fl.joaat(n) == mv & 0xffffffff), None)
    except (fl.FeatureError, ValueError, IndexError, KeyError):
        out['model'] = None
    return out


def catalogue():
    """Every kit the page offers: catalogue tattoos, hair, piercings and garments of both characters, and the game's
    hair styles (hairdata). {id, n name, k kind, c whose}."""
    import items
    import hairdata
    seen, out = set(), []
    for h, e in items.ITEMS.items():
        if e.get('k') not in ('tattoo', 'hair', 'piercing', 'clothing') or e.get('l') == 3:
            continue
        hid = '%08x' % h
        seen.add(hid)
        out.append({'id': hid, 'n': name(h) or e.get('n') or hid, 'k': e['k'], 'c': e.get('c', '')})
    for h in hairdata.STYLES:
        hid = '%08x' % h
        if hid in seen:
            continue
        seen.add(hid)
        out.append({'id': hid, 'n': hairdata.NAMES.get(hid) or hid, 'k': 'hair', 'c': 'game'})
    # MY MODS: the game's hair colours, and the cosmetics the item database gives to no character (an extra barber and
    # tattoo set the story doesn't sell: rainbow buzz cuts, ombre faux hawks, ~600 tattoos), c 'npc'
    for h in hairdata.COLOURS:
        hid = '%08x' % h
        if hid in seen or not hairdata.NAMES.get(hid):
            continue
        seen.add(hid)
        out.append({'id': hid, 'n': hairdata.NAMES[hid], 'k': 'colour', 'c': 'game'})
    try:
        import gamewardrobeitems
        extra = gamewardrobeitems.NOT_OFFERED
    except Exception:
        extra = {}
    hairw = re.compile(r'Buzz Cut|Faux Hawk|Hawk|Cornrow|Buns?|Ponytail|Braid|Quiff|Mullet|Skullet|Slick|Pixie|Lob|Bob|Fade|Afro|Locs|Twist|Undercut|Spiky|Bangs|Crop|Tuck|Pompadour|Mohawk|Dread|Curl|Updo|Pigtail|Top Knot|Fringe|Headband|Clip|Shag|Flat Top|Side Part|Straight|Wavy', re.I)
    colw = re.compile(r'Blonde|Brown|Platinum|Copper|Auburn|Lilac|Taupe|Chestnut|Ombr|Balayage|Highlights|Pastel|Burgundy|Jet Black|Off Black|Denim Blue|Strawberry|Variegated', re.I)
    count = {}
    for hid, v in sorted(extra.items(), key=lambda kv: str(kv[1][0])):
        nm = v[0]
        if v[1] != 'cosmetic' or not nm or nm == 'None':
            continue
        if hid in seen:
            out = [x for x in out if x['id'] != hid]     # a hairdata style or colour: the game's own name instead
        h = int(hid, 16)
        k = 'hair' if h in hairdata.STYLES or hairw.search(nm) else 'colour' if h in hairdata.COLOURS or colw.search(nm) else 'tattoo'
        nm = nm.replace('�', 'e')
        count[(k, nm)] = count.get((k, nm), 0) + 1
        seen.add(hid)
        out.append({'id': hid, 'n': nm if count[(k, nm)] == 1 else '%s (%d)' % (nm, count[(k, nm)]), 'k': k, 'c': 'npc'})
    out.sort(key=lambda x: (x['k'], x['n'].lower()))
    return out


def _norm(edit):
    if not isinstance(edit, dict):
        raise fl.FeatureError('bad_request')
    plan, model = {}, None
    for k, v in edit.items():
        if k == 'model':
            model = _hex(v) if v else None
        elif k in WHO:
            if not isinstance(v, dict):
                raise fl.FeatureError('bad_request')
            add = [_hex(x) for x in v.get('add') or []]
            drop = [_hex(x) for x in v.get('drop') or []]
            if add or drop:
                plan[k] = (add, set(drop))
        else:
            raise fl.FeatureError('not_offered', k)
    return plan, model


def apply(b, edit):
    plan, model = _norm(edit)
    sv = fl.Save(b)
    log = []
    if plan:
        t = bytes(sv.text(LOOKS))
        for who, (add, drop) in plan.items():
            recs = _records(t, who)
            if not recs:
                raise fl.FeatureError('entry_missing', who)
            added = dropped = 0
            for slot, a, z, names, texts in sorted(recs, key=lambda r: -r[1]):
                keep = [x for n, x in zip(names, texts) if n not in drop]
                dropped += len(texts) - len(keep)
                have = {n for n in names if n is not None and n not in drop}
                new = [(KIT_TXT % (h, BASE)).encode() for h in dict.fromkeys(add) if h not in have]
                added += len(new)
                arr = b'[' + b','.join(keep + new) + b']'
                json.loads(arr)
                t = t[:a] + arr + t[z:]
            log.append({'what': FEATURE, 'feature': FEATURE, 'character': who,
                        'label': 'My Mods character glitch (%s)' % P.NAME[who],
                        'from': '%d kits taken off' % dropped if dropped else '-',
                        'to': '; '.join(name(h) or '%08x' % h for h in add) or '-', 'records': len(recs),
                        'added': added, 'dropped': dropped})
        sv.set_text(LOOKS, t)
    if model is not None:
        pt = bytes(sv.text(PED))
        vs, ve, old = _model(pt)
        if old & 0xffffffff != model:
            sv.set_text(PED, pt[:vs] + b'%d' % model + pt[ve:])
            nm = lambda h: next((lbl for n, lbl in MODELS if fl.joaat(n) == h), '%08x' % h)
            log.append({'what': FEATURE, 'feature': FEATURE, 'label': 'My Mods player model swap',
                        'from': nm(old & 0xffffffff), 'to': nm(model)})
    if not log:
        return b, log
    out = sv.build()
    s2 = fl.Save(out)
    if len(s2.secs) != len(sv.secs):
        raise fl.FeatureError('verify_failed')
    return out, log
