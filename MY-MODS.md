# Save Garage: My Mods edition

A modified copy of [Save Garage](https://github.com/NotHGM/save-garage) 1.56.0 by NotHGM, with one big extra:
**put parts from any GTA VI vehicle on your own car**, see it in 3D first, and write it into your save.
It is not the official Save Garage; NotHGM does not make, check or support it. Everything added is marked
**My Mods** in the app.

**Keep a backup of your save. These edits are experimental.** Tested on a PS5: tow rigs (they really tow), derby
parts and police kits on other cars. Liveries from other cars have not been
tested in game yet.

## New in 1.56.0 My Mods, update 3

- **Import 3D models**: a new button at the top of Car Editor Studio. Pick a folder or a `.zip` of high-quality 3D
  car files on your PC, for example `mm-hq.zip` in your Downloads. The studio switches to the full version at once,
  with no restart. While none are imported, a window in the middle of the studio says so and takes you there.
- The picker shows what it found before you import, and the result lists what came in: cars, parts, rims, tyres,
  plates and textures. Importing again adds to what is already there. A full set of 184 cars (a 1.9 GB zip) took
  about 20 seconds in testing.
- With the 3D models imported, the studio's 3D quality starts on **High** until you pick another one.
- **Handling from other cars** (experimental, Car tab): steering angle, grip and drag, tyre grip type, engine
  upgrade, extra torque, air intake, turbo and supercharger, brakes, ride height and suspension setups, borrowed
  from the few cars that have them. Every list and option has a plain name and a line that says what it changes.
  You pick from the game's own options: a save can't hold a number of your own. Only the steering angle is tested
  in game on another car.
- **Ready-made presets** (Presets tab): "Carbon like the game's Elegy" and "Tight turning (steering angle +1.31)".
  Experimental.

## New in 1.56.0 My Mods, update 2

- The **Merge Cars** tab is now called **Car Editor Studio**. Closing it goes back to Your garages; the old Workbench
  is one link under its **More** tab.
- Scroll wheel zooms the editor's 3D view. **Parts only** hides your car; click a part from another car to take it off.
- One-click looks (police car, cement mixer, tow truck ...) are drawn again: while one is on, the car is shown on the
  basic model.
- Share codes are about a third as long (`SGT3.`); older `SGT2.` codes still import. The code box shows the whole code.
- Rim colours draw on cars that store them as "Paint Type / Specular Colour" (Comet S2 and others).
- Rows whose options the 3D view can't draw say "not shown in 3D".
- Presets tab: wheel and window glitches removed; the aircraft liveries became **Glitched tires** (Mammatus only).
- Fixes: borrowed fitment replaces fitment already in the save; borrowed rim size uses this car's stock rim; "Undo all
  on this car" keeps what is saved and can be undone; the Share & import tab no longer breaks the Garage page; fitment
  lists are in one number order; several wrong "drawn / not drawn" labels.

## New in 1.56.0 My Mods

- Built on official Save Garage 1.56.0.
- **Car Studio**: the **Merge Cars** tab now opens a full-screen 3D editor with a garage background. The Workbench
  from before is under its **More** tab, now with **Stickers** and **Glitch lab** tabs.
- **Presets tab**: the one-click looks as on/off buttons; save a car's whole tune under a name, put it on another
  car, pass it on as a share code and import codes.
- **Back to factory** for a single car (Car tab).
- **Fitment from other cars** (experimental): tyre width, tyre radius, rim size, rim offset, wheel spacing and camber
  borrowed from a car that has them. Tested on a PS5 once: it applies, but front/rear and the largest steps did not
  match the 3D view.
- After loading a save, parts that aren't factory are marked and merged parts are listed with **Take off**.
- Numbered option lists are sorted by value; carbon weaves have short names.
- Pending merges from the 1.55 build move over when the save is opened.

Fitment, handling, the full option lists and rims, custom presets, share codes and the Merge tab inside the studio
need the high-quality 3D car files, which are **not part of this download**. Bring them in with **Import 3D models**
at the top of the studio: a folder, or a zip such as `mm-hq.zip`. Without them the studio shows the basic car view
with the one-click looks and the Workbench.

## Download

Get **Save Garage My Mods.zip** from [Releases](../../releases), unzip it anywhere and run `Save Garage.exe`
(Windows 10/11). Close the official Save Garage first. Automatic updates are **off** in this build: an official
update would replace it and remove My Mods.

## Tutorial: parts from other cars

1. **Get your save** the normal way (Download page, from your PS5). Park the car you want to change in a garage
   first: only parked cars can be written.
2. Open **Garage** and the **Car Editor Studio** tab (next to Mod shop), then pick your car. For the Workbench described below, open its **More** tab and choose Workbench. The **Mod shop** tab is Save
   Garage's own editor, unchanged, including its own "parts from other cars". The **Workbench** (My Mods) sits beside the 3D view with
   tabs: **Quick looks**, **Other cars**, **Own parts**, **Liveries**, **Paint, plate** and **More**. Only the open tab
   scrolls; the 3D view stays in sight.
3. **Quick looks**: one click for a whole look, sorted by kind (work trucks, police, off-road, fun ...). For example
   *Tow truck*, *Police car*, *Cement mixer*, *Tank turret*, *Helicopter rotor*, and the extras you buy in the game's mod
   shops: **snorkels**, **smoke stacks**, **searchlights**, beacons, bed lights, spare wheels. Click it again to take it off.
4. **See and change a look**: every look that's on is listed at the top of Quick looks (or click its name above the 3D
   view). Open it to see each part: 👁 hides one so you can spot it in 3D, ✕ removes it from the look.
5. **Click a part in 3D**: parts from other cars glow yellow under the pointer; click one to **Hide** or **Remove** it.
   **Parts only** hides your car so you can reach every part.
6. **Other cars**: search a car name (`Buffalo`, `Flatbed`) or a part (`tow hook`, `light bar`, `wheels`), pick a donor
   and click its parts. **Liveries**: any car's livery, plus **standout looks**: the stickers of the game's standout
   cars, with the real standout picture where there is one. **Randomize** above the 3D view rolls a random look.
7. Click **Save edits to this save**, then **Send** the save back to the PS5 as usual. Load the save in the game and look in
   your garage.

### Good to know

- **Can't be saved?** A red box in the panel says why: the car isn't parked, or it is shared with another save
  record. Park it in a garage, download again, try again.
- **Start fresh** (More tab): takes every part from other cars off every car in the save: this session's, and the
  ones My Mods saved before on this PC.
- **After a restart** your saved part changes come back as they were (More tab: "Saved before"), so saving
  another edit keeps them.
- **Parts from an old save** (put on, saved, played in game, downloaded again): the More tab lists them under
  "Already in the save from before", each with **Take off**. **Remove leftovers: ALL cars** takes off every one of
  them on every car and keeps your liveries and the parts you put on now. It compares each car with your downloads
  from before you first used My Mods on this PC (the first time takes a few seconds). Rims and tyres are kept.
- **F5 / the refresh button** reloads the page and keeps your unsaved edits.
- **No new download every time**: Save Garage reopens your last download when it starts, even after you sent it
  back. Sending it puts that copy back on the PS5, so anything you did in game since the last send is lost
  (autosaves too). Download fresh after progress you want to keep.
- Parts sit where the donor had them. On a much smaller or bigger car they can float or clip: that's the fun.
- Nothing here adds a part the game doesn't have: it only moves the game's own parts between vehicles.

## What changed in the code

`engine/garage.py` (part swaps, parked cars from street records editable),
`engine/app.py` (reload without restart, original-save lookup for Start fresh, reopen last download, updates off),
`engine/mmhq.py` (Import 3D models: brings a folder or zip of car files into `ui/mm-hq` and indexes it),
`ui/app.js`, `ui/garage3d.js`, `ui/viewer3d.js`, `ui/styles.css`, `ui/mm-studio.css` (the panel, the studio, presets, 3D preview, slot names).

Licence: GPL-3.0 with the additional terms in [NOTICE](NOTICE), as the original. GTA VI artwork is © Rockstar
Games / Take-Two Interactive and not covered by the GPL. Not made, approved or endorsed by Rockstar Games,
Take-Two Interactive or NotHGM.
