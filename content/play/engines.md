---
title: "Pick an engine"
description: "Hexenwail, uHexen2, FTEQW and the browser ports — what each is for, and how to install it."
weight: 20
updated: "2026-12-19"
verified: "2026-12-19"
verifiedAgainst: "Hexenwail 0.8.1.9 Linux ZIP with NixOS loader and libraries: retail demo1 and expansion keep1 with just the paks. Hexenwail 0.8.1.8 Windows ZIP: demo under Wine 11, PowerShell 7 on Linux, no native Windows test; the 0.8.1.9 Windows ZIP has the same file list and was not rerun. Hammer of Thyrion 1.5.9 on Linux: h2patch on retail 1.11, damaged, missing and demo files; no 1.03 disc test. Mac Source Ports 1.5.10-20261120: bundle and instructions checked, not run on macOS"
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
Use the release packages for regular play. To try an unreleased fix, see
[nightly and pull request builds](/development/#builds).

## Windows

Download the [Windows x86-64 ZIP](/files/#hexenwail) and choose **Extract All**
in File Explorer. Use a new folder you can write to, not a previous install.
Keep the DLLs and the `gamecode` folder beside `hexenwail.exe`. You'll need
an OpenGL 4.3 driver.

### Free demo on Windows {#windows-demo}

1. [Download, verify and extract the November demo](/play/get-the-game/#install-the-demo-by-hand).
   The Windows ZIP no longer includes a downloader. The archive says `linux`
   because of the engine inside it. You only need the game data.
2. Check that `data1\pak0.pak` and `data1\progs.dat` are in the folder
   containing `hexenwail.exe`. [Can't find them?](/play/troubleshooting/#windows-demo)
3. Double-click `hexenwail.exe` and [start a new game](#first-game).

### Full game on Windows

For retail Hexen II 1.11 with **Bundled** gamecode, copy `pak0.pak` and
`pak1.pak` from the game's `data1` into the ZIP's `data1` folder. Run
`hexenwail.exe`. To play Portal of Praevus too, add `portals\pak3.pak`
and run `.\hexenwail.exe -portals` in PowerShell from the same folder.
For Raven's original gamecode, [keep the loose files too](#where-the-files-go).

## Linux

Run `getconf GNU_LIBC_VERSION` in a terminal. The **0.8.1.9** ZIP and
AppImage target glibc 2.41 (Debian 13) or newer. On older systems use the
[Flatpak or browser version](/play/troubleshooting/#glibc).

Pick one:

- [**AppImage**](/files/#hexenwail-appimage): for retail play, put the file
  beside your [retail `data1` folder](#where-the-files-go) and make it executable with `chmod +x`.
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

For Hexenwail 0.8.1.9 with **Bundled** gamecode and retail 1.11, you need
only the two `data1` paks below. For Portal of Praevus, add `portals/pak3.pak`
and launch with `-portals`. For Raven's original gamecode, keep the other
files too. Copy the **contents** of each folder into its counterpart,
not into a second `data1/data1` folder.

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
check the gamecode setting before reinstalling. To check your location without
restarting, open the console with `~` during play, type `status` and press
Enter. Look for `map: demo1`. Don't type `map demo1`: that starts a fresh
game and discards unsaved progress.

See [save locations](/play/installing-mods/#where-your-saves-go) or
[import a jsHexen2 save](/play/installing-mods/#jshexen2-saves).
For CD tracks, see [Music from your CDs](/play/music/).
