---
title: "Hammer of Thyrion downloads"
description: "Hammer of Thyrion 1.5.9 and game data 1.29b — sources, per-platform binaries and where to get them."
updated: "2026-12-17"
---

The [Hammer of Thyrion 1.5.9 release notes](https://sourceforge.net/projects/uhexen2/files/Hammer%20of%20Thyrion/1.5.9/)
are dated **31 May 2018**. The Linux packages followed on **6 June**.
For Hexenwail and other engines, see the [downloads catalogue](/files/).

{{< warn >}}
To play the full game you need `pak0.pak` and `pak1.pak` from a retail copy of
Hexen II. The engine and utilities packages don’t include them.
{{< /warn >}}

## Source

To change the engine, extract the [engine and tools TGZ](/files/#hot-engine-source)
and start with `hexen2source-1.5.9/docs/COMPILE`. For platforms other than
Linux and Unix, [the release notes](https://sourceforge.net/projects/uhexen2/files/Hammer%20of%20Thyrion/1.5.9/Source/)
also call for [platform headers and libraries](/files/#hot-oslibs). Extract
that archive **inside** `hexen2source-1.5.9` so `oslibs/` sits beside `engine/`.
The [library sources](/files/#hot-oslibs-source) unpack to `oslibs-source/`
instead. You don't need either library package to edit HexenC.

### Rebuild both Hexen II programs {#compile-gamecode}

On Linux x86-64, put the [gamecode TGZ](/files/#hot-gamecode) and
[utilities TGZ](/files/#uhexen2-utils-linux) in an empty folder.
[Verify the downloads](/files/#checksums), then run these commands there.
You don't need the retail PAKs or a game installation.
If you chose the alternate download, use `gamedata-src-1.29b.tgz`
in the first command. Only the filename differs.

```sh
tar -xzf hexen2source-gamecode-1.5.9.tgz
tar -xzf hexen2-utils-1.5.9-linux-x86_64.tgz
hcc="$PWD/hexen2-1.5.9/utils/hcc"
cd gamecode-1.29b/hc/h2
"$hcc" -os
"$hcc" -os -name progs2.src
wc -c progs.dat progs2.dat
```

Look for `object file progs.dat` and `object file progs2.dat`. The unedited
build produced **886,592** and **837,016** bytes respectively. Both matched
the corresponding files in `data1/` in the [1.5.9 Windows 32-bit ZIP](/files/#uhexen2-win32)
byte for byte. The archive name uses **1.5.9**, but the scripts inside are
**1.29b**. Keep this build separate from [Hexenwail’s HexenC lesson](/modding/hexenc/),
which uses different sources and a different compiler.

## Binaries

Packaged builds are available for Linux x86, Linux x86_64, Windows 32-bit and 64-bit,
Mac OS X, OS/2, DOS, AROS, MorphOS and AmigaOS. Check the platform folder for
separate HexenWorld packages. The two shareware demo versions — November 1997
and August 1997 — are packaged as well.
For Windows choose the [64-bit ZIP](/files/#uhexen2) or
[32-bit ZIP](/files/#uhexen2-win32). For Linux choose the
[x86-64 TGZ](/files/#uhexen2-linux) or [32-bit x86 TGZ](/files/#uhexen2-linux-i586).
Both unpack to `hexen2-1.5.9/`. Don't extract one over the other.

### Play the demo with Hammer of Thyrion {#demo-pak}

For **Hexenwail**, use [the full demo TGZ](/play/get-the-game/#install-the-demo-by-hand).
The smaller PAK download here has no `progs.dat`. Hammer of Thyrion
supplies its own in the base package.

On Linux x86-64, put the [base TGZ](/files/#uhexen2-linux) and the
[November 1997 demo PAK archive](/files/#hot-demo-pak) in an **empty**
folder. [Check both downloads](/files/#checksums) and read the included
`SUBLICENSE.doc` before playing. Don't mix the demo and retail files.

```sh
tar -xzf hexen2-1.5.9-linux-x86_64.tgz
tar -xzkf hexen2demo-pakfiles-1.11.tgz -C hexen2-1.5.9 data1/pak0.pak SUBLICENSE.doc
cd hexen2-1.5.9
```

Keep the engine's `data1/hexen.rc` and `data1/default.cfg`. In
`hexen2-1.5.9`, run `./glhexen2 +playerclass 1 +map demo1`. The Paladin
should start facing the winged statue in Blackmarsh. If the program
won't start, check `README.deps` for the required libraries.

## Hexen II utilities

Choose **`hexen2-utils`**, not the engine or `hexenworld-utils`. Each link
opens the catalogue entry with the download, exact byte count and SHA-256.
Run the command in the download folder **before extracting** and compare the
hash with the catalogue.

| Package | Check the archive |
|---|---|
| [Windows x86-64 ZIP](/files/#uhexen2-utils) | PowerShell: `Get-FileHash .\hexen2-utils-1.5.9-win64.zip -Algorithm SHA256` |
| [Windows 32-bit ZIP](/files/#uhexen2-utils-win32) | PowerShell: `Get-FileHash .\hexen2-utils-1.5.9-win32.zip -Algorithm SHA256` |
| [Linux x86-64 TGZ](/files/#uhexen2-utils-linux) | `sha256sum hexen2-utils-1.5.9-linux-x86_64.tgz` |
| [Linux 32-bit x86 TGZ](/files/#uhexen2-utils-linux-i586) | `sha256sum hexen2-utils-1.5.9-linux-i586.tgz` |

All four unpack to `hexen2-1.5.9/utils/`. Start with `docs/README` there.
The collection combines Raven’s original and mission-pack tools with community
utilities. On Windows the programs have an `.exe` extension.

- **Inspect a PAK:** `paklist` lists the contents. Give `pakx` a filename after
  the PAK path to extract just that file; without one it extracts everything.
- **Work on a map:** `qbsp`, `vis` and `light` build the map, calculate visibility
  and bake lighting. `jsh2colour` generates a coloured `.lit` file for an existing
  BSP. For the [starter room](/modding/getting-set-up/), use ericw-tools instead.
- **Compile HexenC:** `hcc` reads `progs.src` to build `progs.dat`. This is
  Hammer of Thyrion’s compiler. The [HexenC lesson](/modding/hexenc/) uses
  Hexenwail’s patched `jshexen2-hcc` build instead.

### Extract one file without unpacking the game

From `hexen2-1.5.9/utils/` on Linux, substitute the path to a retail copy
of `pak0.pak`:

```sh
./paklist /path/to/data1/pak0.pak | grep maplist
./pakx /path/to/data1/pak0.pak maplist.txt
```

The first command shows the name stored in the PAK. The second writes just
`maplist.txt` in the current directory. Work in a folder where you won't
overwrite a file you want to keep.

### Open a Hexen II font or texture {#lmp2pcx}

Use the `lmp2pcx` shipped in **`hexen2-utils`**. It converts every file
of the selected type in the current directory, not its subdirectories.
For a **WAD**, try [replacing the starter room's walls](/modding/getting-set-up/#wall-texture).
For a **BSP**, [recover the embedded textures](/modding/getting-set-up/#bsp-textures)
with `bsp2wal` before running `lmp2pcx -wal`.
For an **LMP**, here's how to inspect the console font on Linux.

Start in a clean `hexen2-1.5.9/utils/` folder, with the retail game at
`~/hexen2`. Don't run this over a previous extraction.

```sh
./pakx "$HOME/hexen2/data1/pak0.pak" gfx/menu/conchars.lmp
cd gfx/menu
../../lmp2pcx -lmp
```

Open `outfiles/conchars.tga` or `outfiles/conchars.pcx` under `gfx/menu`.
You should see a **256 × 128** sheet of characters. If the colours look
wrong, check for a stray `palette.lmp` in `gfx/menu/`. With no palette
file there the tool prints `Using embedded hexen2 palette.`

## HexenWorld utilities

To **join** or **host a match**, get the [client or game server](/play/multiplayer/#hexenworld)
instead. These tools manage a directory of servers (`hwmaster`, `hwmquery`)
or a server’s remote console (`hwrcon`, `hwterm`).

Choose one archive for your system:

- **Windows:** [x86-64 ZIP](/files/#hw-utils-win64) or
  [32-bit ZIP](/files/#hw-utils-win32). Only the x86-64 filename says
  **1.5.8**. The 32-bit file is `hexenworld-utils-1.5.9-win32.zip`.
- **Linux:** [x86-64 TGZ](/files/#hw-utils-linux) or
  [32-bit x86 TGZ](/files/#hw-utils-linux-i586).

All four unpack to `hexen2-1.5.9/hw_utils/`. Each program has a matching
`.txt` manual there.

### Is the master offline or just empty?

On an **offline Linux machine**, open two terminals in `hw_utils/`.
No game files are needed. The master listens on all interfaces, so
disconnect from the network for this test.

1. In the first terminal run `./hwmaster -port 26910`. Wait for
   `HW master 1.2.7 initialized`.
2. In the second run `./hwmquery 127.0.0.1:26910`. A reply ending in
   `NONE` means the master answered but has no registered servers.
3. Type `quit` in the first terminal. Repeat the query. Now you should
   see `timeout waiting for reply`. On a network, check the address and
   UDP port before assuming the master is down. Both tools default to
   **26900** if you omit the port.

## Game data

**Already installed Hammer of Thyrion 1.5.9?** Skip the
[1.29b update](/files/#hot-gamedata). Its five compiled programs match
the Windows x86-64 base and HexenWorld ZIPs byte for byte. For the
[HexenC sources](/files/#hot-gamecode), choose the source archive instead.

**Building from source?** Extract `gamedata-all-1.29b.tgz` into an empty
folder. It starts directly with `data1/`, `portals/`, `hw/`, `siege/` and
`patchdat/`. Keep these beside one another in your new installation.
Don't unpack over a working game: the archive includes `data1/autoexec.cfg`
and `hw/server.cfg`. You'll still need the [retail PAKs](/play/engines/#hammer-of-thyrion)
and, for HexenWorld, [pak4.pak](/files/#hexenworld-pakfiles).

To see what changed in Barbican, open `data1/maps/demo2.txt`. It explains
why the Old Tower teleport used to drop you straight onto two pickups.
The matching `demo2.ent` moves the destination, the Mill Key and the Tome
of Power without replacing the map. These fixes expect **1.11** maps,
not the unpatched 1.03 CD.

## Source repository

Day-to-day development happens in the project's git repository at
[sourceforge.net/p/uhexen2/uhexen2](https://sourceforge.net/p/uhexen2/uhexen2/).
