---
title: "Pick an engine"
description: "Hexenwail, uHexen2, FTEQW and the browser ports — what each is for, and how to install it."
weight: 20
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.3 demo: Win64 under Wine 11, installer in PowerShell 7 on Linux. Hammer of Thyrion 1.5.9 on Linux: h2patch on retail 1.11, damaged, missing and demo files; no 1.03 disc or native Windows test. Mac Source Ports 1.5.10-20261120: bundle and instructions checked, not run on macOS"
---

The 1997 executable does not work well on modern systems. These engines read
the original game data, but they don't all speak the same multiplayer protocol.

| Engine | Best for | State |
|---|---|---|
| [**Hexenwail**](https://github.com/hexenwail/hexenwail) | modern PCs and the Steam Deck: OpenGL 4.3, gamepads, high resolutions | active |
| [**uHexen2 / Hammer of Thyrion**](#hammer-of-thyrion) | native [Mac app](#macos); separate HexenWorld client used for the [public server checks](/community/servers/) | upstream 1.5.9 release; newer Mac Source Ports build |
| [**Shanjaq's uHexen2 fork**](#shanjaq) | mods that specifically call for this fork | archived Windows development build |
| [**FTEQW**](#fteqw) | a multi-game engine for Hexen II and Portal of Praevus; [not network-compatible with other Hexen II engines](https://fte.triptohell.info/readme#hexen2) | active |
| [Hexenwail in the browser](https://hexenwail.github.io/hexenwail/) | trying it without installing anything | active |

## Hammer of Thyrion {#hammer-of-thyrion}

For **uHexen2 1.5.9**, extract the Windows ZIP
([64-bit](/files/#uhexen2) or [32-bit](/files/#uhexen2-win32)) or the Linux TGZ
([x86-64](/files/#uhexen2-linux) or [32-bit x86](/files/#uhexen2-linux-i586))
into a new folder. Inside `hexen2-1.5.9`, put your [retail](/play/get-the-game/) `pak0.pak` and
`pak1.pak` in `data1`. Keep the loose files supplied by the port. If you
copied the files from CD, [check the PAK versions](#cd-patch) before playing.

- **Windows:** launch `glh2.exe` (OpenGL) or `h2.exe` (software).
- **Linux:** check `README.deps` for the SDL 1.2, Ogg/Vorbis and libmad
  libraries. The `i586` build needs the 32-bit versions. From
  `hexen2-1.5.9`, run `./glhexen2` or `./hexen2`.
- **Mac:** choose the [bundle for your Mac](#macos) below.

For **HexenWorld**, [get the matching client](/play/multiplayer/#hammer-of-thyrion).
The Windows and Linux base packages alone can't join those servers.

### Check an original CD install {#cd-patch}

`h2patch` updates **copies** of the original 1.03 retail PAKs to 1.11
in place. It's not a dry run. Keep the originals safe and close the game.
Don't use it on the demo or on `portals/pak3.pak`.

On Linux, open a terminal in `hexen2-1.5.9`, **one level above** `data1/`.
Keep `patchdat/` beside `data1/`. Make the two copies writable and run:

```sh
chmod u+w data1/pak0.pak data1/pak1.pak
./h2patch
```

**Read both results**, not just the last line.

- `already patched (v1.11)` followed by `checksumming... OK` for both
  files means you're done. `0 file(s) patched` is normal here.
- `checksum mismatch!` means **stop and recopy that PAK**. The patcher
  [skips a damaged file of the expected size](https://github.com/sezero/uhexen2/blob/uhexen2-1.5.9/h2patch/h2patch3.c#L733-L745)
  and can still exit successfully.
- `cannot find!` means one of the two files is missing. Check the
  directory and lowercase filenames. `not supported by h2patch!` can
  mean you've copied the demo PAK instead of retail.

If any files were patched, run `./h2patch` again and check for two `OK`
results. For a second check, compare `md5sum data1/pak0.pak data1/pak1.pak`
with the two values in `docs/README` inside the package.

### Shanjaq’s fork {#shanjaq}

If a mod calls for **Shanjaq r6303**, the [archived Windows RAR](/files/#shanjaq)
is a community upload. Its checksum identifies that copy, not who built it.
The [source repository](https://github.com/shanjaq/uhexen2) has no release
tag tying it to this archive.

The `ShanjaqDevR6303` folder contains 64-bit `glh2.exe`, `h2.exe` and
`h2ded.exe`, but no `data1` folder or HexenWorld client. `README-win.txt`
describes the stock 1.5.9 packages. Keep the fork separate from a working
installation. We checked the archive contents, not a Windows play session.
For [joining HexenWorld](/play/multiplayer/#hammer-of-thyrion), use the
matched Hammer of Thyrion packages instead.

## FTEQW

Extract the ZIP into your [retail Hexen II folder](/play/get-the-game/),
beside `data1`, not inside it. Open a terminal there and use
[`-hexen2` to select the game](https://github.com/fte-team/fteqw/blob/2025-09-27/fteqw_readme.txt#L48-L64):

- [**Windows x86-64**](/files/#fteqw) (PowerShell): `.\fteqw64.exe -hexen2`
- [**Linux x86-64**](/files/#fteqw-linux): `./fteqw64 -hexen2`. This build
  needs glibc 2.38 or newer and the OpenSSL 3 libraries.

The Windows and Linux instructions below are for **Hexenwail**.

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
   The [helper](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/scripts/get_demo.ps1)
   uses Windows PowerShell and `tar.exe` (included since Windows 10 version 1803).
3. Wait for **Installed the demo data to** followed by the path. The `data1`
   folder already in the ZIP should now contain `pak0.pak` and `progs.dat`.
   [No files or a second data1 folder?](/play/troubleshooting/#windows-demo)
4. Double-click **`hexenwail.exe`** in the extracted folder and
   [start a new game](#first-game). Next time, skip the helper.

### Full game on Windows

Extract the ZIP into your Hexen II folder, the one that holds `data1`.
Leave Raven's `glh2.exe` in place. If you prefer a separate folder, copy
the [whole retail `data1` folder](/play/get-the-game/) into it. Keep loose
files such as `PROGS.DAT` alongside the paks. Skip `get_demo.cmd` and run
`hexenwail.exe`.

## Linux

Run `getconf GNU_LIBC_VERSION` in a terminal. The **0.8.1.6** ZIP and
AppImage target glibc 2.41 (Debian 13) or newer. On older systems use the
[Flatpak or browser version](/play/troubleshooting/#glibc).

Pick one:

- [**AppImage**](/files/#hexenwail-appimage): for retail play, put the file
  beside your complete `data1` folder and make it executable with `chmod +x`.
  For the demo, [use a new folder](#appimage-demo).
- [**Flatpak**](/files/#hexenwail-flatpak): download the `.flatpak` and follow
  the [install and launch commands](/play/troubleshooting/#glibc). For retail
  play, put `data1/` and, if you own the expansion, `portals/` under
  `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/`. Hexenwail is not on
  Flathub: install each new bundle the same way, keeping `--user` if you used
  it originally.
- [**ZIP**](/files/#hexenwail-linux): `hexenwail-<version>-linux-x86_64.zip`, extracted into your Hexen II folder. The
  engine is `linux-x86_64/bin/hexenwail`; start it from the Hexen II folder,
  `./linux-x86_64/bin/hexenwail`, because it reads game data from the folder it is started
  in, not the one it sits in (or pass `-basedir <folder>`).

All three need an OpenGL 4.3 driver and the usual desktop libraries (X11 or Wayland, audio).

### Free demo with the AppImage {#appimage-demo}

Save the [AppImage](/files/#hexenwail-appimage) in a new, writable folder,
separate from any retail game. Rename it `Hexenwail.AppImage`, then open
a terminal in that folder:

```sh
chmod +x Hexenwail.AppImage
./Hexenwail.AppImage --get-demo .
./Hexenwail.AppImage
```

The **dot after the space** installs `data1` beside the AppImage. Keep
them together. Next time run only the last command.

If you leave out the dot, the AppImage installs the demo in your
[Linux user data folder](/play/installing-mods/#where-your-saves-go)
instead. That's normally `~/.local/share/hexen2/`, but an existing
`~/.hexen2/` takes priority. Use the dot to keep demo data out of that folder.

### Free demo with the Linux ZIP {#linux-zip-demo}

Extract the [Linux x86-64 ZIP](/files/#hexenwail-linux) into a new folder.
Open a terminal there, where you can see `linux-x86_64`, and run:

```sh
./linux-x86_64/get_demo.sh
./linux-x86_64/bin/hexenwail
```

The first command installs `data1` beside `linux-x86_64`. Next time, run
only the second command from the same folder.

Both demo installers need `curl` or `wget`, `tar` and `sha256sum` or `shasum`.
If the download fails, [install the demo by hand](/play/get-the-game/#install-the-demo-by-hand).
After launch, [start a new game](#first-game).

## macOS

On **Apple silicon or a 64-bit Intel Mac**, use the
[Mac Source Ports DMG](/files/#uhexen2-universal). It runs Hammer of
Thyrion, not Hexenwail. For Hexenwail itself, use the
[browser version](https://hexenwail.github.io/hexenwail/).

1. Open the DMG and drag `uhexen2.app` to **Applications**.
2. In Finder, press **Command+Shift+G**, enter
   `~/Library/Application Support/` and press **Return**. Create a folder
   named `Hexen2` there if it doesn't exist.
3. Copy your [complete retail `data1` folder](/play/get-the-game/#what-you-actually-need)
   into `Hexen2`. Check that `Hexen2/data1/pak0.pak` and `Hexen2/data1/pak1.pak`
   are both there. Open `uhexen2` from **Applications**.

[Mac Source Ports](https://www.macsourceports.com/game/hexen2/) uses this
Library folder, **not** a folder beside the app. Its DMG has no HexenWorld client.

**Older Intel and PowerPC Macs:** the [1.5.9 ZIP](/files/#uhexen2-macos)
includes HexenWorld but has no native Apple silicon build. Its `README.txt`
says to move the whole `Hexen II` folder to `/Applications`, put your retail
`pak0.pak` and `pak1.pak` in its `data1` folder and open `Hexen II gl.app`
or `Hexen II.app`. Neither package was playtested here on macOS.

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
    ├── progs.dat
    ├── hexen.rc
    ├── strings.txt
    ├── puzzles.txt
    └── infolist.txt
```

**`CL_LoadInfoStrings: couldn't load infolist.txt`** means the expansion
started but couldn't read its objective text. Restore the complete `portals`
folder from your installation, including the loose text files. Replacing
`progs.dat` won't supply them.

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

See [save locations](/play/installing-mods/#where-your-saves-go) or
[import a jsHexen2 save](/play/installing-mods/#jshexen2-saves).
For CD tracks, see [Music from your CDs](/play/music/).
