# Save Garage: My Mods edition

A modified copy of [Save Garage](https://github.com/NotHGM/save-garage) 1.54.0 by NotHGM, with one big extra:
**put parts from any GTA VI vehicle on your own car**, see it in 3D first, and write it into your save.
It is not the official Save Garage; NotHGM does not make, check or support it. Everything added is marked
**My Mods** in the app.

**Keep a backup of your save. These edits are experimental.** Tested on a PS5: tow rigs (they really tow), derby
parts and police kits on other cars. The monster truck look glitches. Engine swaps and liveries from other cars
have not been tested in game yet.

## Download

Get **Save Garage My Mods.zip** from [Releases](../../releases), unzip it anywhere and run `Save Garage.exe`
(Windows 10/11). Close the official Save Garage first. Automatic updates are **off** in this build: an official
update would replace it and remove My Mods.

## Tutorial: parts from other cars

1. **Get your save** the normal way (Download page, from your PS5). Park the car you want to change in a garage
   first: only parked cars can be written.
2. Open **Garage**, pick your car, open its **Mod shop**. Scroll to **Parts from other cars (My Mods)**.
3. **Pick a donor.** Type in the search box: a car name (`Buffalo`, `Flatbed`), or a part (`tow hook`, `light bar`,
   `rotor`, `digger`, `wheels`). Click a donor car's tile.
4. **Take parts.** Each slot of the donor shows its parts as tiles. Click one to put it on your car; click again to
   take it off. The 3D view on the right shows the result straight away (drag to turn it).
5. **Or use a preset**: one click for a whole look, for example *Tow truck*, *Big tow truck*, *Police car*,
   *Cement mixer*, *Tank turret*, *Digger arm*, *Helicopter rotor*, *Boat motors*, *Giant tyres*, *INSANE (all at once)*.
6. **Liveries from every car**: open that section and click any car's livery to paint it on yours (it is made for its
   own car, so it can look stretched).
7. **Performance (untested)**: *Supercar engine* puts a supercar's engine upgrade on any car, bike included;
   *Sport brakes* the sport brake discs.
8. Click **Save edits to this save**, then **Send** the save back to the PS5 as usual. Load the save in the game and look in
   your garage.

### Good to know

- **Can't be saved?** A red box in the panel says why: the car isn't parked, or it is shared with another save
  record. Park it in a garage, download again, try again.
- **Start fresh**: the *Start fresh: take parts from other cars off ALL cars* button takes every added part off every car in the save (it
  compares with the save as it was downloaded).
- **F5 / the refresh button** reloads the page and keeps your unsaved edits.
- **No new download every time**: Save Garage reopens your last download when it starts, even after you sent it
  back. Sending it puts that copy back on the PS5, so anything you did in game since the last send is lost
  (autosaves too). Download fresh after progress you want to keep.
- Parts sit where the donor had them. On a much smaller or bigger car they can float or clip: that's the fun.
- Nothing here adds a part the game doesn't have: it only moves the game's own parts between vehicles.

## What changed in the code

`engine/garage.py` (part swaps, engine/brake rows, parked cars from street records editable),
`engine/app.py` (reload without restart, original-save lookup for Start fresh, reopen last download, updates off),
`ui/app.js`, `ui/garage3d.js`, `ui/viewer3d.js`, `ui/styles.css` (the panel, presets, 3D preview, slot names).

Licence: GPL-3.0 with the additional terms in [NOTICE](NOTICE), as the original. GTA VI artwork is © Rockstar
Games / Take-Two Interactive and not covered by the GPL. Not made, approved or endorsed by Rockstar Games,
Take-Two Interactive or NotHGM.
