---
title: "Troubleshooting"
description: "The modern equivalent of the old glide2x.dll FAQ entry."
weight: 60
updated: "2026-12-17"
verified: "2026-12-11"
---

In 2000 the front page of hexenworld.com answered one question above all others:

> **Q:** I get a message "A required file glide2x.dll was not found"
> **A:** This is only required if you have a 3Dfx video card…

Here is the 2026 list. The messages quoted are Hexenwail's; other engines word theirs
differently.

## "Unable to find a proper Hexen II installation"

The engine did not find the game data. It wants a `data1` folder containing `pak0.pak`
(and `pak1.pak` for the full game), and the message names the folder it looked in.

- **You own the game** (Steam, GOG or the CD): copy that installation's `data1` folder to
  the place the message names. See [Get the game](/play/get-the-game/).
- **You do not**: Raven's free three-level 1997 demo works. Hexenwail's downloads carry a
  helper that fetches and verifies it: `get_demo.cmd` beside `hexenwail.exe` on Windows
  (double-click it); on Linux, from your Hexen II folder, `./linux-x86_64/get_demo.sh`
  (the AppImage: `--get-demo`).

### The demo installed in `data1/data1` {#nested-demo}

The Windows ZIP for 0.8.1.1 already has a `data1` folder with a README.
Its `get_demo.cmd` can put the demo in a second `data1` folder inside it.
The [0.8.1.3 download](/files/#hexenwail) includes the corrected helper.
If you see `data1\data1\pak0.pak`, move the **contents** of the inner folder
up one level, so `data1\pak0.pak` sits under the folder with `hexenwail.exe`.
You do not need to download it again. Do not overwrite existing game files;
keep the demo separate from a retail installation.

## "PR_LoadProgs: couldn't load progs.dat" {#missing-gamecode}

If the menu opens but starting a map fails, check for `PROGS.DAT` directly
inside `data1`. The two retail paks don't contain the gamecode. Hexenwail can
use its own updated version only after it finds the original.

Restore the missing files from your retail installation, including `PROGS2.DAT`,
`Hexen.rc` and `Strings.txt`. Keep existing saves and settings. For Portal of
Praevus, restore the complete `portals` folder, not just `pak3.pak`. See the
[folder layout](/play/engines/#where-the-files-go).

## No music

A new Hexen II install starts with *Music Volume* at zero: Raven's `default.cfg` sets it
that way. Raise it in **Options → Sound**, and check that *Music Type* is ALL CODECS.
See [audio setup](/play/configuration/#audio-read-this-first).

**Old Flatpak?** Bundles before 0.7.8-beta.r24 shipped without a soundfont. Even some
later builds included one but could not use it. The GitHub bundle does not update itself:
[install the current bundle](/play/engines/#linux). If your game data is still under
`~/.var/app/com.github.bobberb.hexenwail/.hexen2/`, copy it into
`~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` without overwriting newer saves.

## The wrong music plays, or my CD rips are ignored

Usually the rips are in the wrong folder or still named `trackNN`. Portal of Praevus rips go
in `portals/music`, not `data1/music`. See [Music from your CDs](/play/music/#troubleshooting).

## Linux: `GLIBC_2.43` not found {#glibc}

This error occurs before the engine looks for game files. Both the 0.8.1.3
Linux ZIP and the AppImage use the same executable. Switching between them or
downloading the demo again won't fix it. Don't replace the system C library.

Use the [browser version](https://hexenwail.github.io/hexenwail/) or the separately
built [Flatpak](/play/engines/#linux). With Flatpak installed and Flathub configured
for the runtime, download the `.flatpak` from the
[release page](https://github.com/hexenwail/hexenwail/releases) and run these
commands in your download folder (adjust the version if necessary):

```sh
flatpak install --user ./hexenwail-0.8.1.3.flatpak
flatpak run io.github.hexenwail.hexenwail
```

With no game data installed, the launcher offers to download the demo.
Already have the game? Put your complete `data1` folder under
`~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` first.

## It will not start: "Couldn't create gl context" or "Required GL 4.3 shader functions not found"

Hexenwail needs OpenGL 4.3. Any graphics hardware from the last decade has it, but some
virtual machines, remote desktops and very old laptops do not. Update the graphics driver
first. If the hardware really cannot do it, play [in the browser](/play/engines/), which
needs only WebGL2, or use an engine with an older OpenGL renderer, such as uHexen2.

## Black screen, or the wrong monitor mode

A fullscreen mode the display does not accept. Start in a window and pick a mode from
**Options → Display** once the game is running:

```sh
hexenwail -window
```

or, in the console, `vid_fullscreen 0`.

## The mouse feels wrong

Hexenwail reads the mouse raw (`m_rawinput 1`), so pointer acceleration from the operating
system does not apply. It does smooth the mouse by default; turn that off with
`m_filter 0`. If it does not look up and down at all, turn on **Options → Game → Mouse
Look** (`freelook 1`). See [Mouse](/play/configuration/#mouse).

## A crash, or something that looks wrong

Report it on the engine's bug tracker or the [Discord](/community/), with:

- the engine and its version: type `version` in the console;
- the map: its name is shown when it loads;
- what you did just before it happened.

`condump` writes everything currently in the console to a text file in your user
directory, which is the most useful thing to attach.
