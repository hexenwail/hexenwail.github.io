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

Get these archives from the [1.5.9 release folder](https://sourceforge.net/projects/uhexen2/files/Hammer%20of%20Thyrion/1.5.9/).

| Archive | Contents |
|---|---|
| `hexen2source-1.5.9.tgz` | Engine, HexenWorld and the utilities |
| `hexen2source-gamecode-1.5.9.tgz` | Game code: Hexen II, mission pack, HexenWorld, Siege |
| `hexen2source-oslibs-1.5.9.tgz` | OS-specific headers and libraries |
| `hexen2source-oslibs-source-1.5.9.tgz` | Sources for the bundled third-party libraries |

## Binaries

Packaged builds are available for Linux x86, Linux x86_64, Windows 32-bit and 64-bit,
Mac OS X, OS/2, DOS, AROS, MorphOS and AmigaOS. Check the platform folder for
separate HexenWorld packages. The two shareware demo versions — November 1997
and August 1997 — are packaged as well.
For the 64-bit game, use the [Windows ZIP](/files/#uhexen2) or
[Linux archive](/files/#uhexen2-linux).

## Hexen II utilities

Choose **`hexen2-utils`**, not the engine or `hexenworld-utils`. Each link
opens the catalogue entry with the download, exact byte count and SHA-256.
Run the command in the download folder **before extracting** and compare the
hash with the catalogue.

| Package | Check the archive |
|---|---|
| [Windows x86-64 ZIP](/files/#uhexen2-utils) | PowerShell: `Get-FileHash .\hexen2-utils-1.5.9-win64.zip -Algorithm SHA256` |
| [Linux x86-64 TGZ](/files/#uhexen2-utils-linux) | `sha256sum hexen2-utils-1.5.9-linux-x86_64.tgz` |

Both archives unpack to `hexen2-1.5.9/utils/`. Start with `docs/README` there.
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

## Game data

The all-inclusive, up-to-date data package is `gamedata-all-1.29b.tgz`. The HexenWorld
pak files and the HexenC source archive are distributed from the same place:
[Hexen2 GameData](https://sourceforge.net/projects/uhexen2/files/Hexen2%20GameData/).

## Source repository

Day-to-day development happens in the project's git repository at
[sourceforge.net/p/uhexen2/uhexen2](https://sourceforge.net/p/uhexen2/uhexen2/).
