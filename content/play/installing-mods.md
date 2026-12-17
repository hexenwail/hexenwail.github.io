---
title: "Installing mods and map packs"
description: "Install a map or mod without replacing game files, find your saves and import a jsHexen2 hub into a new slot."
weight: 50
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail on Linux. Single maps: 0.8.1.8, Levels menu and separate user directory with retail Hexen II and Portal of Praevus. Map packs: 0.8.1.3 Linux ZIP with retail Hexen II. Weapon mods: 0.8.1.8, retail Blackmarsh with and without a nested mod folder. Import: 0.8.1.4 Linux ZIP with Portal of Praevus and a generated two-map version 5 save, not an original jsHexen2 session."
---

Start with a working [retail installation](/play/engines/#where-the-files-go).
Open the archive **before** extracting it. A mod's `pak0.pak` or `progs.dat`
can have exactly the same name as a game file. **Never replace the originals
in `data1`.**

## A single map

[Privateer's Hold](/maps/privateers-hold/) contains two files with the same
name but different extensions. Copy `PrivateersHold.bsp` to `data1/maps/`
(create `maps` if needed). The `.map` is the editor source. Start Hexen II,
save any game in progress, open the console with the key below Esc and type:

```
map PrivateersHold
```

Leave off `.bsp`. If another map includes a matching `.lit` file, keep it
beside the BSP. Maps made for a specific mod go in **that mod's** `maps/`
folder instead.

### Find an installed map {#find-map}

On Linux, if you can't write to the game installation, use the
[directory shown by `userdir is:`](#where-your-saves-go). Create
`data1/maps/` or `portals/maps/` **under that directory**. You don't
need a second copy of the retail PAKs.

1. For [The Temple of Chaos](/maps/temple-of-chaos/#install-and-play),
   put `temchaos.bsp` in `data1/maps/`. Enter `maplist temch` in the
   console. Look for `temchaos`, **not** the title on the download page.
2. Enter `menu_maps` to open **Levels**. Type `temch` to narrow the list.
   Press **Enter** on `temchaos`, then choose a difficulty to start.
3. **No maps found?** Enter `path`. Is the folder containing `maps/`
   listed? [Buried Spire](/maps/buried-spire/#install-and-play) goes in
   `portals/maps/`. With `-noportals`, `maplist buried` won't see it.
   Restart with `-portals` and try again.

On Linux with Hexenwail 0.8.1.8, an uppercase `.BSP` can load by name
but be missing from the list. For [Ominous Inaugural](/maps/ominous-inaugural/#install-and-play),
rename `MARTIMH1.BSP` to `martimh1.bsp` and use the deathmatch instructions
instead of starting a solo game.

## A pack or mod

Look at the first level of the archive:

- [Fortress of Four Doors](/maps/fortress-of-four-doors/) already contains
  `fo4d/`. Extract it **beside** `data1`. Keep `strings.txt` and the other
  files with the maps. This pack uses the base game's code.
- [Ahumado’s Skull](/maps/ahumados-skull/) has **no enclosing folder**.
  Create `ahumado/` beside `data1` and extract the ZIP into it. Leave its
  `pak0.pak` intact.
- [Rino’s two mission packs](/maps/mission-pack-by-rino/#install-and-play)
  come in one collection. Keep `mpbyrino/` and `mpbyrino2/` separate:
  each has a different `pak0.pak`.

For Privateer’s Hold, Fortress and Ahumado, the important paths are:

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

### The mod is active but the weapon hasn't changed {#weapon-mods}

`game` tells you the selected **folder**, not which `progs.dat` the
engine loaded. For example, [Deadly Sheep](/maps/deadly-sheep/#fire-sheep-at-the-angel-in-blackmarsh)
can report `Current game directory: spike` while the Assassin still fires
ordinary bolts.

Start Blackmarsh with `-noportals -game spike +map demo1`. Check the last
[`Gamecode:` line in the log](/play/troubleshooting/#gamecode):

- `data1/PROGS.DAT` and `Raven 1.11` mean the original game is running.
  Quit and check for `spike/spike/PROGS.DAT`. Move the contents of the
  inner folder up one level, **not** into `data1`.
- `spike/PROGS.DAT` and `Third-party` mean the mod loaded. The uppercase
  filename from the ZIP works on Linux too. Now check the class and weapon.

For [Super Gauntlets](/maps/super-gauntlets/#punch-a-tree-in-blackmarsh),
look for `superg/PROGS.DAT` instead. Select the Paladin and land a punch
with blue mana in reserve. A swing at empty air won't spend any.

## Where your saves go

Playing in a browser? [Back up or restore your slots](#browser-saves)
instead of looking for a desktop folder.

Look for `userdir is:` in the startup log. Under that directory, find the
folder for the active game or mod. **Portal of Praevus saves go in `portals`**,
even when playing the original campaign through the expansion. The two
campaigns share `data1/config.cfg`. A mod such as `fo4d` has its own
settings and saves in `fo4d`.

| System | Parent directory |
|---|---|
| Windows | Normally the folder you start `hexenwail.exe` from |
| Linux ZIP or AppImage | `~/.hexen2/` if it exists; otherwise `$XDG_DATA_HOME/hexen2/`, normally `~/.local/share/hexen2/` |
| Flatpak | `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` |

For example, `save castle` in Fortress creates `fo4d/castle/`. To back it
up, copy the **whole save folder**, including `info.dat` and the `.gip`
files. Restore it under the same mod and enter `load castle` with that mod
active. A loose BSP played from `data1` shares the base game's save slots.

## Back up and restore browser saves {#browser-saves}

In [browser Hexenwail](/play/get-the-game/#browser), **sync** writes to
this site's storage in this browser profile, not to a cloud account.
Clearing site data or choosing **remove all files & saves** erases the
local copy. The keyboard icon below the game opens **keys and settings**.
Under **Storage and diagnostics**, “best-effort” means the browser can
also discard data when space runs low.

1. Press **F2**, select an unused slot and press **Enter**. Release the
   mouse with **Esc** if needed. Choose **files → stop & sync** and wait
   for the launcher to return.
2. Open the keyboard icon → **Saves → export saves**. Keep the downloaded
   `.hexenwail-save.zip` intact. It contains numbered slots (`s0`, `s1`,
   etc.), **not** a console save named `castle`, settings or game files.
3. **Back up any saves at the destination separately first.** Install the
   same game data there. For a mod, use the keyboard icon → **Game →
   Import mod folder** or **Import mod .zip** and keep the same mod name.
4. Before starting the game, go to **Saves**. Choose the mode **before**
   clicking **import saves** and selecting the original ZIP:
   - **merge** adds new slots and keeps unrelated slots. If both copies
     have `data1/s0`, the incoming slot replaces the whole local `s0`,
     even if it's older.
   - **replace** removes all numbered slots not in the backup, even for
     other games and mods.
5. Check the date and mode. Cancel on missing or different game data and
   fix that first. After **Imported**, reload, start the same game or mod
   and press **F3** to load the slot. Keep both backups until you've
   checked your progress.

**Manifest missing** or **hash mismatch**? Use an unedited export, not
a ZIP of a desktop save folder or a game download. Save imports allow
512 save files, 64 MiB each and 256 MiB total (ZIP and unpacked).

## Import a jsHexen2 save {#jshexen2-saves}

Hexenwail can't load a jsHexen2 1.21.01 save directly. This example converts
a **version 5** single-player save into a new slot named `imported`. It uses
the jsHexen2 gamecode shipped in the **Hexenwail 0.8.1.4 desktop ZIP**.
That choice requires [Portal of Praevus](/play/engines/#where-the-files-go),
even for an original campaign map. For other gamecode, see
[the compatibility notes](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/USAGE.md#game-data-paths).

1. Start the expansion once to create its save folder. Close both games.
   Back up your saves. Only import a save you trust.
2. In the folder containing `data1` and `portals`, create `old/s0` and
   copy the **contents** of the old slot into it. You should have
   `old/s0/info.dat` and a `.gip` file for each visited map. Keep them
   together so you can return to earlier parts of the hub.
3. Create `tools` beside `old`. Save both
   [import_jshexen2.py](https://raw.githubusercontent.com/hexenwail/hexenwail/0.8.1.4/tools/import_jshexen2.py)
   and [qcdis.py](https://raw.githubusercontent.com/hexenwail/hexenwail/0.8.1.4/tools/qcdis.py)
   there. You need Python 3. The scripts aren't in the game ZIP.
4. Open a terminal in the folder containing `old` and `tools`. The **parent**
   of the destination must exist. Don't create `imported` yourself.
   Run the first command for your system. Only launch the game after it
   prints `Imported` and the number of maps.

**Windows (Command Prompt)** with the default save location:

```bat
py -3 tools\import_jshexen2.py --progs gamecode\variants\jshexen2\portals\progs.dat old\s0 portals\imported
hexenwail.exe -portals +sv_gamecode 3 +load imported
```

**Linux ZIP** — replace the last path in the Python command if your
[save location](#where-your-saves-go) differs:

```sh
python3 tools/import_jshexen2.py \
  --progs linux-x86_64/share/hexenwail/variants/jshexen2/portals/progs.dat \
  old/s0 ~/.local/share/hexen2/portals/imported
./linux-x86_64/bin/hexenwail -portals +sv_gamecode 3 +load imported
```

Check the map and your inventory. Use `save migrated` in the console
with an **unused** name, then `load migrated` to check the new save.
Keep the original until you've also gone back through a hub portal.

- **File exists:** even an empty `imported` folder is protected. Choose
  another name in both commands.
- **Missing active map:** copy the whole slot again, not just `info.dat`.
- **Missing field or function:** the save and `progs.dat` don't match.
  Use the gamecode you intend to play with for both conversion and loading.
  Don't delete fields from a save to get past the check.
