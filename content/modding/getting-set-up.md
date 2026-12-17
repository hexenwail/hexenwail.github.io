---
title: "Getting set up: TrenchBroom to first compile"
description: "Install the editor and compilers, configure them for Hexen II, and run your own map."
weight: 10
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "ericw-tools 2.0.0-alpha11 and Hexenwail 0.8.1 on Linux (starter map); TrenchBroom 2026.2 manual and Hexen 2 game config (editor steps)"
authors: ["Editor"]
entities: ["worldspawn", "info_player_start", "light"]
tags: ["setup", "trenchbroom"]
---

Start with a room known to compile, then change it. If you can walk around the
room and see your change, the editor, compilers and game agree on which map to use.

## What you need

1. Hexen II, installed, with its retail `data1` folder.
2. [TrenchBroom](/files/#trenchbroom) — the editor.
3. [ericw-tools](/files/#ericw-tools) — extract the whole archive. Add the directory
   containing `qbsp`, `vis` and `light` to your `PATH` and open a new terminal.
4. [Hexenwail](/play/engines/) to run the result.

Create an empty working folder **outside** the game. Right-click these two links
and save both files there, keeping their names (no extra `.txt`):

- [mymap.map](/modding/getting-set-up/mymap.map) — the editable room, one player start and a light.
- [room.wad](/modding/getting-set-up/room.wad) — floor, wall and ceiling textures
  plus `skip`, a compiler material. Don't paint visible surfaces with `skip`.

These are original practice materials. You can edit and reuse them in your maps.

## Configuring TrenchBroom for Hexen II

TrenchBroom ships the game configuration and entity definitions (`Hexen2.fgd`).
In Preferences, select **Hexen 2** and browse to your game folder. If you type
the path instead, press Enter to apply it. For example:

```
Preferences ▸ Hexen 2
  Game Path:  C:\Games\Hexen2
```

Open `mymap.map` with **Browse**. If asked, pick the game **Hexen 2** and map
format **Hexen2**. The map's `worldspawn` has a `wad` property set to `room.wad`.
Both TrenchBroom and `qbsp` use that property to find the textures. If they are
missing in the editor, select `wad` in the entity properties and use **+** to
locate the file. Choose a path relative to the map so the folder stays portable.

{{< note >}}
The single most common mistake: pointing the game path at `data1` instead of at the folder
*containing* `data1`. TrenchBroom looks for `data1` inside the path you give it.
{{< /note >}}

## What's in the room?

Six solid brushes enclose a space 256 units across and 192 high. The floor's
top surface is at `z = 0`. The `info_player_start` at `0 0 32` faces north
(`angle` is `90`). The `light` at `0 0 128` has brightness `300`. Both points
are **inside the air space**, not inside a brush.

To build the same shell from scratch, set the grid to 16, draw one solid box
from `-144 -144 -16` to `144 144 208`, select it and choose **Edit → CSG →
Hollow**. The grid size sets the wall thickness. Add the WAD and the two point
entities above. Save under a new name so you still have the example to compare.

## Compiling

Open a terminal **in the folder with both files**. Run these commands in order,
stopping if a tool reports an error. `-hexen2` chooses the Hexen II collision
hulls. `vis` calculates visibility, then `light` bakes the lighting; `-extra4`
samples a 4×4 grid per point for smoother shadows.

```sh
qbsp  -hexen2 mymap.map
vis   mymap.bsp
light -extra4 mymap.bsp
```

## Run it and make a change

Create `maps` inside `data1` if needed. Copy **`mymap.bsp`** there, not the
`.map` or the WAD: the compiled map includes the textures. The final path in
the example is `C:\Games\Hexen2\data1\maps\mymap.bsp`.

Launch Hexenwail with `-noportals +map mymap`. If you're already playing Hexen II,
open the console with the key below Esc, type `map mymap` and press Enter.
You should be able to walk up to a brick wall. Now move the light
to `96 0 128` in the editor, save, repeat **all three** commands, replace the BSP
and run `map mymap` again. The east wall should now be brighter than the west.

Ready to add an enemy? Build a [spider ambush](/modding/spider-ambush/) in this room.

## When it does not work

- **Leaked.** See [Fixing a leak](/modding/fixing-leaks/).
- **Missing textures.** Look for WAD warnings in `qbsp`'s output. The editor can
  show textures even if the compiler cannot find the WAD from its working folder.
- **Map not found or unchanged.** Check the new BSP's timestamp and destination.
  Use `map mymap`, not `map mymap.bsp`. The console command `path` lists the
  directories the running engine actually searches.
- **Black.** You forgot the `light` entity, or skipped the light stage.
- **Silent.** That is not a map problem — see [audio setup](/play/configuration/).
