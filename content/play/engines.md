---
title: "Pick an engine"
description: "Hexenwail, uHexen2, FTEQW and the browser ports — what each is for, and how to install it."
weight: 20
updated: "2026-12-17"
verified: "2026-12-11"
---

The 1997 executable does not work well on modern systems. Every engine below is a descendant
of the source code Raven released under the GPL in 2000, and all of them read the same game
data.

| Engine | Best for | State |
|---|---|---|
| [**Hexenwail**](https://github.com/hexenwail/hexenwail) | modern PCs and the Steam Deck: OpenGL 4.3, gamepads, high resolutions | active |
| [**uHexen2 / Hammer of Thyrion**](https://sourceforge.net/projects/uhexen2/) | the reference engine: most faithful to the original, runs almost anywhere | last release 1.5.9, 2018 |
| [**Shanjaq's uHexen2 fork**](https://github.com/shanjaq/uhexen2) | the classic community mods built and tested against it | final build `uhexen2-r6303` |
| [**FTEQW**](https://www.fteqw.org/) | a multi-game engine that also plays Hexen II and HexenWorld | active |
| [Hexenwail in the browser](https://hexenwail.github.io/hexenwail/) | trying it without installing anything | active |

The rest of this page installs Hexenwail. The other engines carry their own instructions.

## Windows

1. Download `hexenwail-<version>-windows-x86_64.zip` from the
   [releases page](https://github.com/hexenwail/hexenwail/releases).
2. Extract it into your Hexen II folder, the one that holds `data1`. It does not replace
   anything: Raven's `glh2.exe` stays where it is. Keep the bundled DLLs and the `gamecode`
   folder beside `hexenwail.exe`.
3. Run `hexenwail.exe`.

Installing in a separate folder? Even if the ZIP's README mentions only the paks,
copy the [whole retail `data1` folder](/play/get-the-game/). The game also needs
loose files such as `PROGS.DAT`.

No Hexen II yet? Run `get_demo.cmd`, in the same folder, for the free demo.
If it finishes but the game still can't find the files, check for a
[second data1 folder](/play/troubleshooting/#nested-demo).

## Linux

Pick one:

- **AppImage**: one file. `chmod +x` it and put it in your Hexen II folder, beside `data1`,
  or keep the game data in `~/.hexen2/data1/`. `--get-demo` fetches the free demo.
- **Flatpak**: download the `.flatpak` from the
  [latest release](https://github.com/hexenwail/hexenwail/releases/latest) and run
  `flatpak install` followed by the filename. Put `data1/` and `portals/` under
  `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/`. Hexenwail is not on Flathub:
  install the next bundle the same way, including `--user` if you used it originally.
- **Zip**: `hexenwail-<version>-linux-x86_64.zip`, extracted into your Hexen II folder. The
  engine is `linux-x86_64/bin/hexenwail`; start it from the Hexen II folder,
  `./linux-x86_64/bin/hexenwail`, because it reads game data from the folder it is started
  in, not the one it sits in (or pass `-basedir <folder>`).

All three need an OpenGL 4.3 driver and the usual desktop libraries (X11 or Wayland, audio).

## macOS

Hexenwail has no macOS build. The options are the browser version, which needs nothing
installed, or uHexen2, whose last release (1.5.9, 2018) includes a macOS build,
`Hexen_II-osx-1.5.9.zip`. That build predates current macOS; whether it still runs there is
untested here.

## Where the files go

Keep the complete retail directories. If the zip already provided a `data1`
folder, copy the **contents** of the game's `data1` into it. Don't create
`data1/data1`. A working retail installation looks like this (some files omitted):

```
Hexen II/                ← start the engine from here
├── hexenwail.exe        ← Windows; on Linux, linux-x86_64/bin/hexenwail
├── data1/
│   ├── pak0.pak
│   ├── pak1.pak
│   ├── PROGS.DAT
│   ├── PROGS2.DAT
│   ├── Hexen.rc
│   └── Strings.txt
└── portals/             ← Portal of Praevus, optional
    ├── pak3.pak
    └── progs.dat
```

To check the installation, open the console with the key below Esc and enter
`map demo1`. If you get a [missing progs.dat error](/play/troubleshooting/#missing-gamecode),
check the loose files before reinstalling the engine.

For save and settings locations, see [Installing mods](/play/installing-mods/#where-your-saves-go). Music ripped from the game
CDs goes in `data1/music/` and `portals/music/`: see [Music from your CDs](/play/music/).
