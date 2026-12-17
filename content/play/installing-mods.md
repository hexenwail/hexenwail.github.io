---
title: "Installing mods and map packs"
description: "Where to put a BSP, a map pack or a mod with its own pak0.pak, how to start it and how to back up your saves."
weight: 50
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.3 Linux x86-64 ZIP with retail Hexen II"
---

Start with a working [retail installation](/play/engines/#where-the-files-go).
Open the archive **before** extracting it. A mod's `pak0.pak` or `progs.dat`
can have exactly the same name as a game file. **Never replace the originals
in `data1`.**

## A single map

[Privateer's Hold](/maps/privateers-hold/) contains two files with the same
name but different extensions. Copy `PrivateersHold.bsp` to `data1/maps/`
(create `maps` if needed). The `.map` is the editor source. Start Hexen II,
open the console with the key below Esc and type:

```
map PrivateersHold
```

Leave off `.bsp`. If another map includes a matching `.lit` file, keep it
beside the BSP. Maps made for a specific mod go in **that mod's** `maps/`
folder instead. To browse the active game's maps, use `menu_maps`.

## A pack or mod

Look at the first level of the archive:

- [Fortress of Four Doors](/maps/fortress-of-four-doors/) already contains
  `fo4d/`. Extract it **beside** `data1`. Keep `strings.txt` and the other
  files with the maps. This pack uses the base game's code.
- [Ahumado’s Skull](/maps/ahumados-skull/) has **no enclosing folder**.
  Create `ahumado/` beside `data1` and extract the ZIP into it. Leave its
  `pak0.pak` intact.

With all three examples installed, the important paths are:

```
Hexen II/
├── data1/
│   ├── pak0.pak            ← retail game
│   ├── pak1.pak
│   └── maps/PrivateersHold.bsp
├── fo4d/
│   ├── strings.txt
│   └── maps/hexn1.bsp
└── ahumado/
    ├── pak0.pak            ← the mod's own archive
    ├── progs.dat
    └── strings.txt
```

## Starting the first level

Selecting a folder and starting a map are separate steps. Save your game
before switching. In Hexenwail, select the folder under **Mods**, then
open the console and enter `map hexn1` for Fortress or `map map1` for
Ahumado. If the menu is still over the level, press **Esc** to close it.

Or open a terminal in the folder containing `data1`. Run **one** of these
lines to select the folder and start its first map in one go.

**Windows (PowerShell)**

```powershell
.\hexenwail.exe -noportals -game fo4d +map hexn1
.\hexenwail.exe -noportals -game ahumado +map map1
```

**Linux (ZIP)**

```sh
./linux-x86_64/bin/hexenwail -noportals -game fo4d +map hexn1
./linux-x86_64/bin/hexenwail -noportals -game ahumado +map map1
```

`-game` takes a folder name, not a path. `-mod` is a synonym in Hexenwail.
These two packs use the base game. Omit `-noportals` for a mod that needs
[Portal of Praevus](/play/get-the-game/); Hexenwail then loads the expansion
underneath the mod if installed.

## Why nothing happened

1. Type `game` by itself in the console. If it prints `data1` instead of
   `fo4d`, the pack isn't active. Check for an extra folder such as
   `fo4d/fo4d/maps/` or `data1/fo4d/`. Move the inner `fo4d` beside `data1`.
2. Type `path` to see where Hexenwail looks for files. For Ahumado’s Skull,
   look for `ahumado/pak0.pak` above the retail files.
3. If the right folder is active but you see the original campaign, enter
   `map hexn1` for Fortress or `map map1` for Ahumado. Use `game data1` to
   switch back to the base game.

The free demo refuses `-game` with “You must have the full version of
Hexen II to play modified games”. Moving the folder won't fix that.

## Where your saves go

Hexenwail keeps saves and `config.cfg` in a subfolder named for the active
game (`data1`, `fo4d`, `ahumado`, etc.). The startup log's `userdir is:`
line gives the parent directory.

| System | Parent directory |
|---|---|
| Windows | Normally the folder you start `hexenwail.exe` from |
| Linux ZIP or AppImage | `~/.hexen2/` if it exists; otherwise `$XDG_DATA_HOME/hexen2/`, normally `~/.local/share/hexen2/` |
| Flatpak | `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` |

For example, `save castle` in Fortress creates `fo4d/castle/`. To back it
up, copy the **whole save folder**, including `info.dat` and the `.gip`
files. Restore it under the same mod and enter `load castle` with that mod
active. A loose BSP played from `data1` shares the base game's save slots.
