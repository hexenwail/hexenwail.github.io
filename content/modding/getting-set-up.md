---
title: "Compiling Hexen II maps with TrenchBroom and ericw-tools"
description: "Set up the editor, compile a .map file and load the BSP in Hexenwail."
aliases: ["/modding/entity-lab/"]
weight: 10
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "TrenchBroom 2026.2, ericw-tools 2.0.0-alpha11 and Hexenwail 0.8.1.4 (0.8.1.6 for the wall texture, pool, class pickups, monster barrier, secret counter and Portal of Praevus objective; 0.8.1.8 for the music cue, chest skins and courtyard) on Linux x86-64; Hammer of Thyrion 1.5.9 bspinfo, bsp2wal and lmp2pcx; MapSearch 1.5 under Wine 11.0"
authors: ["Editor"]
entities:
  - worldspawn
  - info_player_start
  - light
  - func_illusionary
  - func_door_rotating
  - art_tomeofpower
  - art_HealthBoost
  - monster_golem_stone
  - obj_chest2
  - obj_ice
  - trap_shooter
  - func_rotating_movechain
  - func_door_smashing
  - art_sword_and_crown
  - misc_noisemaker
  - weather_dust
  - fx_colorbeam_start
  - fx_colorbeam_end
  - monster_spider_yellow_small
  - trigger_once
  - trigger_counter
  - func_door
  - plaque
  - trigger_objective
tags: ["setup", "trenchbroom"]
---

## What you need

This guide uses [Hexenwail](/play/engines/) with the retail `data1` folder.
Download the editor and compilers for your system:

- **Windows x86-64:** [TrenchBroom](/files/#trenchbroom) and
  [ericw-tools](/files/#ericw-tools).
- **Linux x86-64:** [TrenchBroom](/files/#trenchbroom-linux) and
  [ericw-tools](/files/#ericw-tools-linux).
- **macOS 13 or later:** TrenchBroom for [Apple silicon](/files/#trenchbroom-mac-arm64)
  or [Intel](/files/#trenchbroom-mac-intel), plus [ericw-tools (Intel)](/files/#ericw-tools-mac).

**On a Mac**, check **Apple menu → About This Mac**. Choose the Apple
silicon editor for **Chip** or the Intel editor for **Processor**.
The Darwin compiler ZIP has only Intel executables, so Apple silicon
requires Rosetta to run them. We checked the packages, not a Mac build
of the room. The playtest steps below use Hexenwail on Windows or Linux.

Extract each ZIP into its own folder. Leave the libraries beside `qbsp`,
`vis` and `light`. On Linux, run `chmod +x TrenchBroom.AppImage` in the
editor folder, then `./TrenchBroom.AppImage`.

Create an empty working folder **outside** the game. Right-click these two links
and save both files there, keeping their names (no extra `.txt`):

- [mymap.map](/modding/getting-set-up/mymap.map) — the editable room, one player start and a light.
- [room.wad](/modding/getting-set-up/room.wad) — floor, wall and ceiling textures
  plus `skip`, `clip` and `origin` for the compiler. Keep those three off visible surfaces.

These are original practice materials. You can edit and reuse them in your maps.

## Configuring TrenchBroom for Hexen II

TrenchBroom ships the game configuration and entity definitions (`Hexen2.fgd`).
Open `mymap.map` in TrenchBroom. If asked, choose **Hexen 2** and map
format **Hexen2**. If the room shows a plain grid instead of brick walls:

1. Press **Ctrl+N** to bring up **Select Game**, then **Open preferences**.
2. In **Games**, select **Hexen 2**. Next to **Game Path**, click **…** and
   choose the folder **containing** `data1`, not `data1` itself.
3. Click **OK** to save. Cancel **Select Game** to return to `mymap.map`,
   then press **F5** to reload the textures.

The map's `worldspawn` has a `wad` property set to `room.wad`.
Both TrenchBroom and `qbsp` use that property to find the textures. If they are
missing in the editor, select `wad` in the entity properties and use **+** to
locate the file. Choose a path relative to the map so the folder stays portable.

## What's in the room?

Six solid brushes enclose a space 256 units across and 192 high. The floor's
top surface is at `z = 0`. The [`info_player_start`](/reference/info_player_start/)
at `0 0 32` faces north (`angle` is `90`). The [`light`](/reference/light/)
at `0 0 128` has brightness `300`. Both points are **inside the air space**,
not inside a brush.

To build the same shell from scratch, set the grid to 16, draw one solid box
from `-144 -144 -16` to `144 144 208`, select it and choose **Edit → CSG →
Hollow**. The grid size sets the wall thickness. Add the WAD and the two point
entities above. Save under a new name so you still have the example to compare.

## Compiling

Open a terminal **in the folder with both files**. Add the directory
containing `qbsp`, `vis` and `light` to this terminal's search path.
Replace the example directory with the one you extracted:

- **Windows PowerShell:** `$env:Path = "C:\ericw-tools;$env:Path"`
- **Linux or macOS:** `export PATH="$HOME/ericw-tools:$PATH"`

Run these commands in order. Stop if a tool reports an error. `-hexen2`
selects the game's collision hulls. `vis` calculates visibility and `light`
bakes the lighting into the BSP.

```sh
qbsp  -hexen2 mymap.map
vis   mymap.bsp
light -extra4 mymap.bsp
```

## Loading the BSP

Create `maps` inside `data1` if needed. Copy **`mymap.bsp`** there, not the
`.map` or the WAD: the compiled map includes the textures. The final path in
the example is `C:\Games\Hexen2\data1\maps\mymap.bsp`.

Launch Hexenwail with `-noportals +map mymap`. If you're already playing Hexen II,
open the console with the key below Esc, type `map mymap` and press Enter.

To check that you're loading your own build, select the `light` in
TrenchBroom and change its `origin` from `0 0 128` to `96 0 128`. Save,
rerun all three commands and replace the BSP in `data1/maps`. Reload with
`map mymap`. Facing north from the start, the wall on your right should
now be brighter than the one on your left.

### Choose the room's music {#map-music}

Save a copy of [mymap.map](/modding/getting-set-up/mymap.map) as `cue.map`
beside `room.wad`. In a text editor, add these lines just below
`"wad" "room.wad"` in [worldspawn](/reference/worldspawn/), before the
first brush:

```text
"MIDI" "casa1"
"CD" "2"
```

These pick the same Hexen II song by name and by track number. The retail
game already has the MIDI. Leave off `midi/` and `.mid`.

1. [Compile](#compiling) with `cue` instead of `mymap` and copy `cue.bsp`
   to `data1/maps/`. Note your current Music Type and `developer` setting.
2. Launch with `-noportals +developer 1 +bgmtype midi +bgm_extmusic 0 +map cue`.
   Look for `[x] music (MIDI "casa1", CD track 2)` in the console.
   That's what the map requests. `BGM: playing midi/casa1.mid` confirms
   what actually started.
3. Change only `casa1` to `casa2`, rebuild, replace the BSP and run
   `map cue`. MIDI ONLY now plays `midi/casa2.mid`. With a
   [numbered music pack](/play/music/#music-pack) installed, MUSIC PACK
   still played `music/hexen2/track02.ogg` in our test. To match `casa2`,
   change `CD` to `3` too and rebuild.

Restore your Music Type and `developer` setting, quit and remove
`data1/maps/cue.bsp`. The original `mymap` has no music cue.

### Change the walls without rebuilding {#wall-texture}

Use the floor tiles as a temporary wall texture in **just this room**.
You don't need to edit the BSP or install an image editor.

1. Extract the [Linux Hexen II utilities](/files/#uhexen2-utils-linux).
   In a new folder put a copy of `room.wad` and the `lmp2pcx` program
   from `hexen2-1.5.9/utils/`. This isn't the standalone Quake converter.
2. In that folder run `./lmp2pcx -wad`. Look for `room.wad` and `6 lumps`
   in the output. Open `outfiles/floor.tga` to see the dark square tiles.
3. Beside `data1/maps/`, create `data1/textures/mymap/`. Copy
   `floor.tga` there and rename **the copy** to `wall.tga`. Don't
   overwrite an existing replacement. The folder names the map and the
   filename names the surface to replace.
4. Start Hexenwail with `-noportals +developer 1 +map mymap`. Where
   there were bricks you should now see floor tiles. Look in the console
   for `IMG: "wall" replaced by textures/mymap/wall.tga (64x64)`.

Quit, move your `wall.tga` out of the game and start the map again.
The bricks return. To use your own design, edit a copy of
`outfiles/wall.tga` and put it in that same map folder. Keep the
[map name in the path](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/USAGE.md#external-textures):
`data1/textures/wall.tga` can change other maps that use `wall` too.

### Recover a wall texture from your BSP {#bsp-textures}

Lost the WAD for your own map? If you still have the compiled BSP,
you can recover the images it contains. Try it on the [starter room](#compiling).
You don't need `room.wad` for this step.

1. In an empty folder put a copy of `mymap.bsp` and three programs from
   the [Linux utilities](/files/#uhexen2-utils-linux): `bspinfo`, `bsp2wal`
   and `lmp2pcx`. Run `./bspinfo mymap.bsp`.
2. Read the **textures** line, not `texinfo`. The starter room shows
   `4 textures 16840`. The last number is bytes. With `qbsp -notex` the
   same room shows `4 textures 180`: just the directory and headers.
   **Stop there** if you have that build. The pixels aren't in it, even
   if an older extractor writes files. Recompile without `-notex` using
   the original WAD, or find an earlier BSP that includes the images.
3. For the **16,840-byte** texture lump, run:

   ```sh
   ./bsp2wal mymap.bsp
   cd textures
   ../lmp2pcx -wal
   ```

Open `textures/outfiles/wall.tga` relative to your starting folder.
You should see a **64 × 64** brick pattern. `floor`, `ceil` and `skip`
are there too. All four TGA files matched the ones extracted directly
from `room.wad`. A BSP won't recover unused WAD entries such as `clip`
and `origin`. To try an edit, [install a copy for this map only](#wall-texture).

### Swap a chest's model skin {#model-skins}

Open a fresh copy of [mymap.map](/modding/getting-set-up/mymap.map)
beside `room.wad` in TrenchBroom. Add one [obj_chest2](/reference/obj_chest2/)
point entity. Set `origin` to `0 96 8`, `angle` to `270` and `skin` to `2`.
If `skin` isn't listed, add it as a property on the chest.

1. Save, [compile](#compiling) and copy `mymap.bsp` to `data1/maps/`.
   Launch with `-noportals +playerclass 1 +map mymap`. Look at the front
   of the chest on legs: it has wooden boards and a metal latch.
2. Change only `skin` to `1`. Save, rebuild, replace the BSP and run
   `map mymap`. A winged scarab now spans the front of the same chest.

Use the numbers rather than the names in the original entity notes:
`0` gives a carved face, not plain wood. These three skins are built
into `models/chest2.mdl`. The number applies to this chest alone, not
the room, and other models can use different numbers.

## Troubleshooting

- **Leaked.** See [Fixing a leak](/modding/fixing-leaks/).
- **Missing textures.** Look for WAD warnings in `qbsp`'s output. The editor can
  show textures even if the compiler cannot find the WAD from its working folder.
- **Map not found or unchanged.** Check the new BSP's timestamp and destination.
  Use `map mymap`, not `map mymap.bsp`. The console command `path` lists the
  directories the running engine actually searches.
- **Black.** You forgot the `light` entity, or skipped the light stage.
- **No music.** Check the [worldspawn cue](#map-music) first. If other maps
  are silent too, see [audio setup](/play/configuration/).
- **No spawn function.** A classname can be in the editor but missing from
  the game code. In base Hexen II this includes
  [`func_door_smashing`](/reference/func_door_smashing/),
  [`art_sword_and_crown`](/reference/art_sword_and_crown/) and
  [`misc_noisemaker`](/reference/misc_noisemaker/).
  [`weather_dust`](/reference/weather_dust/),
  [`fx_colorbeam_start`](/reference/fx_colorbeam_start/) and
  [`fx_colorbeam_end`](/reference/fx_colorbeam_end/) need Portal of Praevus.
  Check the console on map load. Use `edicts` to list live entities;
  some change names at startup, e.g. [`obj_ice`](/reference/obj_ice/) becomes `ice`.

## Fix a ladder with clip brushes {#ladders}

Save [ladders.map](/modding/getting-set-up/ladders.map) beside
[room.wad](/modding/getting-set-up/room.wad). If your WAD lacks the
striped `clip` texture, download it again. [Compile the map](#compiling)
using `ladders` instead of `mymap`, copy `ladders.bsp` to `data1/maps/`
and run `map ladders`.

Face the ladders from the start. Line up with the **right** one and walk
straight into it without jumping. You stop halfway. Back down and repeat
on the **left**. You can walk all the way up and collect the Tome of Power.

The two ladders look alike because the rails and rungs are
[func_illusionary](/reference/func_illusionary/) brushes. They have no
collision. What you climb is a staircase of invisible world brushes
with `clip` on every face. Each tread is 8 units deep and rises 16.
The right staircase skips a tread, leaving a 32-unit rise. That's above
[the player's 18-unit step](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/engine/rust/src/sv_phys_walk.rs#L66-L68).

1. Open `ladders.map` in TrenchBroom. Set the grid to 8 and look down
   from above. The working ladder is at `x = -64`, the broken one at
   `x = 64`. Hide the two `func_illusionary` entities to see the steps.
2. Select the fourth `clip` brush on the left, counting from the foot.
   It runs from `y = 40` to `48`, with its top at `z = 64`.
3. Duplicate it and move the copy **128 units along +X** without changing
   its height. The copy should span `x = 32` to `96`. Don't move the rungs.
4. Unhide the ladders, save, rebuild and replace the BSP. Reload with
   `map ladders`. Now either route should take you to the books.

For more examples of separating the visible ladder from its steps, see
[Inky's Stairway to Heaven](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-ladder.html).

## Move a door's hinge to the other side {#hinge}

Save [hinge.map](/modding/getting-set-up/hinge.map) beside
[room.wad](/modding/getting-set-up/room.wad). [Compile](#compiling) with
`hinge` instead of `mymap`, copy `hinge.bsp` to `data1/maps/` and run
`map hinge`. Walk straight ahead and stop when the door starts moving.
The left edge stays put while the right edge swings away from you.
Walk through to the far wall, turn around and watch it close.

The [func_door_rotating](/reference/func_door_rotating/) has two brushes:
the panel and a small cube with `origin` on all six faces. If the cube
is untextured or `qbsp` reports `unable to find texture origin`, download
the WAD again. Look for the crosshair in the editor.
[qbsp](https://ericw-tools.readthedocs.io/en/latest/qbsp.html#texture-origin)
uses its centre as the pivot and removes the cube from the finished map.

1. Open `hinge.map` in TrenchBroom. Set the grid to 8. In the 3D view,
   click just the **16-unit cube** sticking out of the left edge of the
   panel. Its centre is at `-48 0 56`.
2. Move the cube **96 units along +X** to centre it at `48 0 56`.
   Leave the panel and the brick frame where they are.
3. On the door, set `spawnflags` to `2` (**REVERSE**). Leave `flags` at
   `90`: that's the number of degrees to turn. At `speed` `60` the swing
   takes a second and a half.
4. Save, rebuild, replace the BSP and run `map hinge` again. This time
   the **right** edge should stay put and the left should swing away.

If the panel swings **towards** you from the start, you moved the hinge
without reversing the turn. If it spins around the middle instead, check
that the cube still belongs to the door, not `worldspawn`. If walking up
does nothing, clear `targetname` and `health`: a named door waits for a
trigger and one with health needs to be shot.

## Turn the room into a courtyard {#sky}

Keep the ceiling. Deleting it opens a [leak](/modding/fixing-leaks/).
Instead, give the whole brush a sky texture and let `light` shine
sunlight through it.

1. In a fresh working folder, put [mymap.map](/modding/getting-set-up/mymap.map),
   [room.wad](/modding/getting-set-up/room.wad) and a **copy** of your
   retail `data1/pak0.pak`. Create an empty `maps` folder beside them.
   From the working folder run `bsputil -extract-textures pak0.pak/maps/demo1.bsp`.
   `bsputil` comes with ericw-tools and reads the map inside the PAK.
2. Move `maps/demo1.wad` beside `room.wad`. Keep the extracted textures
   and this practice BSP private: they contain game artwork.
3. Open `mymap.map` in TrenchBroom and save as `courtyard.map`. Set
   `worldspawn`'s `wad` to `room.wad;demo1.wad`. Reload textures with
   **F5**. Select the ceiling brush (`z = 192` to `208`) and apply
   `sky001` to **all six faces**. Leave the light in the centre.
4. [Compile](#compiling) with `courtyard` instead of `mymap`. Look for
   `1 SKY brushes` in `qbsp`'s output. If you see `SOLID vs SKY`, check
   the hidden faces for leftover `ceil`. Copy `courtyard.bsp` to
   `data1/maps/` and run `map courtyard`. Look up and stand still:
   grey clouds drift past the brickwork instead of repeating as fixed tiles.

**Add sunlight.** The moving sky alone doesn't brighten the floor.
On `worldspawn`, add `_sunlight` set to `200` and `_sun_mangle` set to
`0 -60 0`. Save, rebuild, replace the BSP and reload. Facing north from
the start, look down: the floor on your right catches the sun while a
strip on the left stays in shadow.

## Make a pool you can walk out of {#water}

Save [pool.map](/modding/getting-set-up/pool.map) and
[pool.wad](/modding/getting-set-up/pool.wad) beside
[room.wad](/modding/getting-set-up/room.wad). You can edit and redistribute
the original pool map and texture. [Compile](#compiling) with `pool` instead
of `mymap`, copy `pool.bsp` to `data1/maps/` and run `map pool`.

Walk straight ahead and pause just inside the water. You're wading on a
shelf. Keep looking level and walk off its edge. Your head goes under.
Hold forward to swim across and walk up the ramp to the Tome of Power.
You don't need to jump.

In TrenchBroom, look at the pool from the side. One `worldspawn` brush
fills the basin from `z = -96` to `0`. Give **all six faces** the `*pool`
texture, including the hidden ones. The leading `*` marks a liquid:
look for one `WATER` brush in `qbsp`'s output. Solid brushes seal the room
and shape the bottom. The ramp rises from the bottom to `z = 16`, above
the waterline.

**Try removing the shallows.** Hide the water brush. Delete only the
solid shelf between `y = -288` and `-128`, with its top at `z = -16`.
Unhide the water, save, rebuild and replace the BSP. Run `map pool` and
pause just inside the water again. This time you sink under the surface:
the water is now 96 units deep instead of 16, without moving the waterline.

## Give each class a different pickup {#classes}

Save [classes.map](/modding/getting-set-up/classes.map) beside
[room.wad](/modding/getting-set-up/room.wad). [Compile](#compiling) with
`classes` instead of `mymap` and copy `classes.bsp` to `data1/maps/`.
Launch Hexenwail with `-noportals +playerclass 1 +skill 1 +map classes`.
Look at the two low platforms from the start. Quit and relaunch with
just the `playerclass` number changed:

| Class | Left | Right |
| --- | --- | --- |
| `1` Paladin | Tome | Empty |
| `2` Crusader | Empty | Flask |
| `3` Necromancer | Tome | Flask |

In TrenchBroom, select the pickups, not the platforms. The `spawnflags`
say who **doesn't** get the item. The [Tome of Power](/reference/art_tomeofpower/)
has `512` (skip Crusader) and the [Quartz Flask](/reference/art_healthboost/)
has `256` (skip Paladin). The engine checks the class at map load in
single player only. [Difficulty filters](/reference/#spawn-filters) use
different values, starting at `4096`.

**Keep the Tome from the Necromancer too.** On the Tome at `-80 64 48`,
change `spawnflags` from `512` to `1536` (`512 + 1024`). Save, rebuild
and replace the BSP. Relaunch with `+playerclass 3`: now only the flask
remains. Try `+skill 0` instead of `+skill 1` and the left platform
stays empty. If the Crusader gets the book, you replaced `512` instead
of adding to it.

**Portal of Praevus:** Copy the rebuilt BSP to `portals/maps/` and use
`-portals +playerclass 5 +skill 1 +map classes`. Press Esc if the menu
is open. The Demoness shares the Necromancer's `1024` filter, so she
also sees only the flask.

## Hold back a stone golem {#monster-barrier}

Save [barrier.map](/modding/getting-set-up/barrier.map) beside
[room.wad](/modding/getting-set-up/room.wad). [Compile](#compiling) with
`barrier` instead of `mymap` and copy `barrier.bsp` to `data1/maps/`.

1. Launch with `-noportals +playerclass 1 +skill 1 +map barrier`.
   Stand still. The [stone golem](/reference/monster_golem_stone/)
   comes after you but stays on the far side of the low brick wall.
2. Relaunch with `+skill 0` instead. The golem's
   [spawnflags](/reference/#spawn-filters) value `4096` leaves it out
   on Easy so you can test the same wall without a fight. Walk straight
   into it. When you stop, keep holding Forward and press Jump. Continue
   to the far end to collect the Tome of Power.
3. In TrenchBroom, select the low `worldspawn` brush across the hall
   from `y = -24` to `24`. Lower only its **top face** from `z = 32`
   to `16`. Save, rebuild and replace the BSP. Relaunch with `+skill 1`
   and stand still again. Now the golem crosses and attacks you.

The wall is solid for both of you. It spans the hall so the golem can't
walk around it, and at 32 units it's too high for it to step up. This
isn't a monster-only filter: don't rely on it to stop flyers or jumpers.

## Count two secrets to open a vault {#secret-counter}

Hexen II [disables Quake’s `trigger_secret`](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/hc/h2/triggers.hc#L461-L494).
You can still count discoveries **in the map** and award a Tome of Power
for finding both. This won’t add a secrets tally to the HUD.

Save [finds.map](/modding/getting-set-up/finds.map) beside
[room.wad](/modding/getting-set-up/room.wad). [Compile](#compiling) with
`finds` instead of `mymap`, copy `finds.bsp` to `data1/maps/` and launch
with `-noportals +map finds`.

1. Face the door and strafe left through the brick wall until you stop.
   **You found a secret area!** Return to the middle and try the same
   wall again. No second message, and the door ahead is still shut.
2. Strafe all the way through the opposite wall. The message appears
   again. Return to the middle, line up with the book and walk through
   the open doorway to collect it.

In TrenchBroom, look for the 32-unit cube just above and in front of
the door. Both hidden areas send it a signal:

- Each side wall is a [func_illusionary](/reference/func_illusionary/).
  Behind each is a **separate** [trigger_once](/reference/trigger_once/)
  with `message` = `400`, `soundtype` = `1` and `target` = `finds`.
  Like the [secret passage](/reference/func_door_secret/#make-a-passage-through-two-walls),
  each announces its discovery just once.
- The [trigger_counter](/reference/trigger_counter/) has `targetname` =
  `finds`, `count` = `2` and `target` = `vault`. It [counts signals, not
  places](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/hc/h2/triggers.hc#L618-L656).
  A repeatable trigger would let the player solve the puzzle on one side.
  Leave **ordered** off so either side can come first.
- The [func_door](/reference/func_door/) with `targetname` = `vault`
  rises (`angle` = `-1`) and stays up (`wait` = `-1`).

**Show progress instead.** Change the counter’s `spawnflags` from `1`
to `0` to clear **nomessage**. Rebuild, replace the BSP and run `map finds`.
Try the right side first this time. Look for **Only 1 more to go...**
and **Sequence completed!** instead of the two discovery messages.

## Show and clear an objective {#objectives}

**Portal of Praevus only.** Save [tasks.map](/modding/signposting/tasks.map)
beside [room.wad](/modding/getting-set-up/room.wad). [Compile](#compiling)
with `tasks` instead of `mymap`, copy `tasks.bsp` to `portals/maps/` and
launch with `-portals +playerclass 1 +map tasks`. Press Esc if the menu
is open.

1. Stand still and hold **O** (`+infoplaque`). You should see just the
   **Objectives** heading. Release the key.
2. Walk straight up to the dark square on the north wall. The
   [plaque](/reference/plaque/) says **Barbican**. Take a short step
   back until the word disappears. Hold **O** again: the **Orb of
   Dakini** task is still there.
3. Back all the way to the opposite wall. Hold **O**: the list is empty.
   Walk up to the plaque again. You can still read it, but **O** shows
   no task. If you went south first, you used up the clear trigger too
   soon. Run `map tasks` to reset the room.

In TrenchBroom, follow each [trigger_once](/reference/trigger_once/)
brush’s `target` to a [trigger_objective](/reference/trigger_objective/)
point with the matching `targetname`. The north brush fires `show_task`
(`spawnflags` = `1`, force on), the south one `clear_task` (`2`, force
off). You need two points because [each removes itself after firing](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/hc/portals/triggers.hc#L2500-L2520).

**Change the task.** Both points use `frags` = `22` for line 23 of
`portals/infolist.txt` (count from zero). Change **both** to `23`,
rebuild, replace the BSP and run `map tasks`. Now the same walk adds
and clears the **Ajanti Dagger** task. Leave the plaque’s `message`
alone: `106` means line 106 of `portals/strings.txt`.

## Source maps

Save these files beside [room.wad](/modding/getting-set-up/room.wad).
Replace `mymap` with the filename stem in the [compile commands](#compiling).

| Source | Entities and settings |
| --- | --- |
| [ladders.map](/modding/getting-set-up/ladders.map) | [Repair a missing clip step](#ladders) without changing the visible ladder. |
| [hinge.map](/modding/getting-set-up/hinge.map) | [Rehang a swinging door](#hinge) with an `origin` brush and `REVERSE`. |
| [pool.map](/modding/getting-set-up/pool.map) + [pool.wad](/modding/getting-set-up/pool.wad) | [Build a pool](#water) with a wading shelf, deep water and an exit ramp. |
| [classes.map](/modding/getting-set-up/classes.map) | [Change pickups by class](#classes) with single-player `spawnflags`. |
| [barrier.map](/modding/getting-set-up/barrier.map) | [Hold back a stone golem](#monster-barrier) with a wall you can jump over, then lower it to let the golem through. |
| [three.map](/modding/getting-set-up/three.map) | [Set a three-button combination](/reference/trigger_counter/#set-a-three-button-combination). Try a wrong order, then reverse the solution with `mangle`. |
| [switchpad.map](/modding/getting-set-up/switchpad.map) | [Switch on a balcony teleporter](/reference/trigger_teleport/#switch-on-a-balcony-teleporter) with a wall button, then try an always-on pad. |
| [mplift.map](/modding/getting-set-up/mplift.map) | [Make a two-button lift](/reference/func_train_mp/#make-a-two-button-lift) with a faster return trip. **Portal of Praevus:** copy the BSP to `portals/maps/` and use `-portals +playerclass 1 +map mplift`. |
| [hubgate.map](/modding/hubs-and-puzzle-pieces/hubgate.map), [hubbones.map](/modding/hubs-and-puzzle-pieces/hubbones.map) | [Two-map hub](/modding/hubs-and-puzzle-pieces/): carry the Bones of Loric back to a locked door. Compile both and start in `hubgate`. |
| [focus.map](/modding/camera/focus.map) | [Camera](/reference/camera_remote/) aimed at `target_null`, spotlight at `info_null` |
| [ambush.map](/modding/spider-ambush/ambush.map) | What wakes the [wall spider](/reference/monster_spider_yellow_small/)? [Find the trigger with MapSearch](#mapsearch). |
| [twofaces.map](/modding/secret-room/twofaces.map) | [Sliding panel](/reference/func_door_secret/) and [passable wall](/reference/func_illusionary/) |
| [finds.map](/modding/getting-set-up/finds.map) | [Count two hidden areas](#secret-counter) in either order to unlock a Tome. |
| [signs.map](/modding/signposting/signs.map), [gated.map](/modding/signposting/gated.map) | [Plaque](/reference/plaque/) readable immediately or after `trigger_activate` |
| [tasks.map](/modding/signposting/tasks.map) | [Show and clear an objective](#objectives) with two one-shot triggers. **Portal of Praevus only.** |
| [lvuptest.map](/modding/co-op-starts/lvuptest.map) | Two [co-op starts](/reference/info_player_coop/) and breakable barrels worth 2,000 base XP each. Start the [server](/play/multiplayer/#dedicated-servers) with `+deathmatch 0 +coop 1 +map lvuptest`. |
| [gallery.map](/modding/entity-lab/gallery.map) | Entities absent from the retail maps, including [ice](/reference/obj_ice/), [spike launchers](/reference/trap_shooter/) and a [rotating attachment](/reference/func_rotating_movechain/) |

### MapSearch: what wakes the spider? {#mapsearch}

Download [Inky’s MapSearch 1.5](/files/#mapsearch) for Windows x86-64.
The author's site uses HTTP. [Compare the SHA-256](/files/) with the
listed checksum before extracting the ZIP into an empty folder.
Save [ambush.map](/modding/spider-ambush/ambush.map) beside `MapSearch1.5.exe`.
You only need the source, not a BSP or WAD.

Rename `(sample)MapSearch-config.xml` to `MapSearch1.5-config.xml`.
In the **uncommented** `<SearchIn>` block, replace the Hexen2 folder path
with a single `.` to search this folder and its subfolders. Open **Command
Prompt** there and run:

```bat
.\MapSearch1.5.exe monster_spider_yellow_small targetname * -l
.\MapSearch1.5.exe * target wake_spider -l
```

The first query finds the [spider’s](/reference/monster_spider_yellow_small/)
`targetname` on line 70: `wake_spider`.
The second looks for **any** class with that `target`. There’s one match:
the [`trigger_once`](/reference/trigger_once/) on line 74. If you change
the spider’s `targetname`, change the trigger’s `target` to match or
crossing it won’t wake the spider.

Keep `-l` (lowercase L) to see the matching lines. Without it, the sample
configuration sends the details to `MapSearch1.5.log` instead.
