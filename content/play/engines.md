---
title: "Pick an engine"
description: "Hexenwail, uHexen2, FTEQW and the browser ports — what each is for, and how to install it."
weight: 20
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.3 demo: Win64 under Wine 11, installer script in PowerShell 7 on Linux (not native Windows)"
---

The 1997 executable does not work well on modern systems. These engines read
the original game data, but they don't all speak the same multiplayer protocol.

| Engine | Best for | State |
|---|---|---|
| [**Hexenwail**](https://github.com/hexenwail/hexenwail) | modern PCs and the Steam Deck: OpenGL 4.3, gamepads, high resolutions | active |
| [**uHexen2 / Hammer of Thyrion**](https://sourceforge.net/projects/uhexen2/) | the reference engine: most faithful to the original, runs almost anywhere | last release 1.5.9, 2018 |
| [**Shanjaq's uHexen2 fork**](https://github.com/shanjaq/uhexen2) | the classic community mods built and tested against it | final build `uhexen2-r6303` |
| [**FTEQW**](https://www.fteqw.org/) | a multi-game engine for Hexen II and Portal of Praevus; [not network-compatible with other Hexen II engines](https://fte.triptohell.info/readme#hexen2) | active |
| [Hexenwail in the browser](https://hexenwail.github.io/hexenwail/) | trying it without installing anything | active |

The rest of this page installs Hexenwail. The other engines carry their own instructions.

## Windows

Download the [Windows x86-64 ZIP](/files/#hexenwail). You need a graphics
driver with OpenGL 4.3. Right-click the ZIP and choose **Extract All**.
Use a folder you can write to: the game saves your settings there. Keep
`hexenwail.exe`, the DLLs and the `gamecode` folder together.

### Free demo on Windows {#windows-demo}

1. Extract the [Windows ZIP](/files/#hexenwail) into a **new folder**,
   separate from any retail game. Open the extracted folder, not the ZIP.
2. Double-click **`get_demo.cmd`**, not `get_demo.ps1`. If both look like
   `get_demo`, [show file name extensions in File Explorer](https://support.microsoft.com/en-us/windows/experience/fileexplorer/file-explorer-in-windows).
   The [helper](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/scripts/get_demo.ps1)
   uses Windows PowerShell and `tar.exe` (included since Windows 10 version 1803).
3. Wait for **Installed the demo data to** followed by the path. The `data1`
   folder already in the ZIP should now contain `pak0.pak` and `progs.dat`.
   [No files or a second data1 folder?](/play/troubleshooting/#windows-demo)
4. Double-click **`hexenwail.exe`** in the extracted folder and
   [start a new game](#first-game). Next time, skip the helper.

### Full game on Windows

Extract the ZIP into your Hexen II folder, the one that holds `data1`.
Leave Raven's `glh2.exe` in place. If you prefer a separate folder, copy
the [whole retail `data1` folder](/play/get-the-game/) into it, even if
the ZIP's README mentions only the paks. You also need loose files such
as `PROGS.DAT`. Skip `get_demo.cmd` and run `hexenwail.exe`.

## Linux

**Check your system first:** the 0.8.1.3 ZIP and AppImage need glibc 2.43 or
newer. Run `getconf GNU_LIBC_VERSION` in a terminal. If the version is older
(for example on Debian 13), use the [Flatpak or browser version](/play/troubleshooting/#glibc).

Pick one:

- [**AppImage**](/files/#hexenwail-appimage): one file. `chmod +x` it and put it in your Hexen II folder, beside `data1`,
  or keep the game data in `~/.hexen2/data1/`. `--get-demo` fetches the free demo.
- [**Flatpak**](/files/#hexenwail-flatpak): download the `.flatpak` and run
  `flatpak install` followed by the filename. Put `data1/` and `portals/` under
  `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/`. Hexenwail is not on Flathub:
  install the next bundle the same way, including `--user` if you used it originally.
- [**ZIP**](/files/#hexenwail-linux): `hexenwail-<version>-linux-x86_64.zip`, extracted into your Hexen II folder. The
  engine is `linux-x86_64/bin/hexenwail`; start it from the Hexen II folder,
  `./linux-x86_64/bin/hexenwail`, because it reads game data from the folder it is started
  in, not the one it sits in (or pass `-basedir <folder>`).

All three need an OpenGL 4.3 driver and the usual desktop libraries (X11 or Wayland, audio).

**Free demo with the Linux ZIP:** download the
[Linux x86-64 ZIP](/files/#hexenwail-linux) and extract it into a new folder.
Open a terminal in that folder, where you can see `linux-x86_64`, and run:

```sh
./linux-x86_64/get_demo.sh
./linux-x86_64/bin/hexenwail
```

The first command needs `curl` or `wget`, `tar` and `sha256sum` or `shasum`.
Run it only once. It installs `data1/pak0.pak` **beside** `linux-x86_64`.
Next time, run just the second command from the same folder.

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

## Start your first game {#first-game}

1. Choose **Single Player → New Game**. Use the arrow keys and Enter.
2. Pick a [class](/play/classes/) and a difficulty. For a first run, try
   **Paladin → Apprentice**. The difficulty names depend on your class.
3. You should arrive in **Blackmarsh** (`demo1`), facing a winged statue.
   The demo and the full game start here. In the demo, press **Up Arrow**
   to walk forward, not W. See [controls and sound](/play/configuration/)
   or [the walkthrough](/play/walkthroughs/) for the first puzzle.

Seeing **New Mission** instead? Portal of Praevus is active. Choose **Old Mission**
for Blackmarsh or **New Mission** for the expansion.

If starting a game gives a [missing progs.dat error](/play/troubleshooting/#missing-gamecode),
check the loose files before reinstalling. To check your location without
restarting, open the console with `~` during play, type `status` and press
Enter. Look for `map: demo1`. Don't type `map demo1`: that starts a fresh
game and discards unsaved progress.

For save and settings locations, see [Installing mods](/play/installing-mods/#where-your-saves-go). Music ripped from the game
CDs goes in `data1/music/` and `portals/music/`: see [Music from your CDs](/play/music/).
