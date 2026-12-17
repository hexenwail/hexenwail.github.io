---
title: "Troubleshooting"
description: "Fix startup errors, missing game files, sound, display and mouse problems in Hexenwail."
weight: 60
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Audio: Hexenwail 0.8.1.4 Linux ZIP with Portal of Praevus, FluidSynth and SDL disk output. Window recovery: 0.8.1.3 Linux ZIP with the free demo"
---

## "Unable to find a proper Hexen II installation"

The engine did not find the game data. It wants a `data1` folder containing `pak0.pak`
(and `pak1.pak` for the full game), and the message names the folder it looked in.

- **You own the game** (Steam, GOG or the CD): copy that installation's `data1` folder to
  the place the message names. See [Get the game](/play/get-the-game/).
- **You do not**: install Raven's free three-level demo on
  [Windows](/play/engines/#windows-demo) or [Linux](/play/engines/#linux).

### Windows: the demo helper didn't install the game {#windows-demo}

Open the extracted folder containing `hexenwail.exe`. Type `cmd` in File
Explorer's address bar and press Enter. Run `get_demo.cmd` there so you
can read the result even if the double-clicked window closed.

- **`pak0.pak already exists`** or **`000-pak0.pk3 already exists`**:
  the helper won't replace an existing installation, even one converted to PK3.
  If the demo is already installed, just run `hexenwail.exe`. Otherwise
  extract the ZIP to a new folder. Don't delete your retail files or saves.
- **`tar.exe not found`** or PowerShell unavailable: the helper needs both.
  You can [play in the browser](https://hexenwail.github.io/hexenwail/)
  without installing them.
- **Download failed:** if your browser can reach SourceForge, you can
  [download and verify the demo by hand](/play/get-the-game/#install-the-demo-by-hand).
- **`checksum mismatch`**: the download didn't match the expected demo.
  Don't use that file. The [helper](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/scripts/get_demo.ps1)
  checks the download before extracting it.

If the helper reported success, check that `data1\pak0.pak` and
`data1\progs.dat` are in the folder you're starting the game from. For a
shortcut, set **Start in** to the folder containing `hexenwail.exe` and
`data1`, not to `data1` itself.

### The demo installed in `data1/data1` {#nested-demo}

The Windows ZIP for 0.8.1.1 already has a `data1` folder with a README.
Its `get_demo.cmd` can put the demo in a second `data1` folder inside it.
The [current Windows ZIP](/files/#hexenwail) includes the corrected helper.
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

Check **in a level**: [startup music](/play/music/#startup-music) is optional.
In **Options → Sound**, raise **Music Volume** and set **MIDI Volume** to
**Same as Music** (`midi_volume -1`). A separate MIDI setting of 0% stays silent
even with Music Volume up. Select **ALL CODECS** and try `music casa1.mid` in the
console to test the original MIDI. If it fails, check the
[startup messages](/play/music/#no-music-at-all) and [audio setup](/play/configuration/#audio-read-this-first).

**No effects either?** Check **Sound Volume** and remove `-nosound` or `-s` from
the launch command. If SDL reports an unavailable audio driver, remove any forced
`SDL_AUDIODRIVER` setting (`dummy` deliberately runs silently). Restart and type
`soundinfo` to check the active sample rate. See the
[0.8.1.4 sound notes](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/USAGE.md#game-text-and-sound).

**Old Flatpak?** Bundles before 0.7.8-beta.r24 shipped without a soundfont. Even some
later builds included one but could not use it. The GitHub bundle does not update itself:
[install the current bundle](/play/engines/#linux). If your game data is still under
`~/.var/app/com.github.bobberb.hexenwail/.hexen2/`, copy it into
`~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` without overwriting newer saves.

## The wrong music plays, or my CD rips are ignored

For **ALL CODECS**, use song names such as `portals/music/tulku1.ogg`. For
**MUSIC PACK**, keep the numbers: `data1/music/portal/track03.ogg` uses singular
`portal`. Type `developer 1` before loading a map and look for `BGM: playing`.
See [music troubleshooting](/play/music/#troubleshooting) for folder priority and file tests.

## Linux: `GLIBC_2.43` not found {#glibc}

This error occurs before the engine looks for game files. Both the 0.8.1.3
Linux ZIP and the AppImage use the same executable. Switching between them or
downloading the demo again won't fix it. Don't replace the system C library.

Run `getconf GNU_LIBC_VERSION`. If it says **2.41 or later**, get the
[0.8.1.4 Linux ZIP](/files/#hexenwail-linux) or
[AppImage](/files/#hexenwail-appimage). These builds target glibc 2.41
(Debian 13), so you can keep your existing game data.

For older systems, use the [browser version](https://hexenwail.github.io/hexenwail/)
or the [Flatpak](/play/engines/#linux). With Flatpak installed and Flathub configured
for the runtime, download the [Flatpak bundle](/files/#hexenwail-flatpak) and run
these commands in your download folder (adjust the version if necessary):

```sh
flatpak install --user ./hexenwail-0.8.1.4.flatpak
flatpak run io.github.hexenwail.hexenwail
```

With no game data installed, the launcher offers to download the demo.
Already have the game? Put your complete `data1` folder under
`~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` first.

## Linux: `libOpenGL.so.0` not found

On Debian, install `libopengl0` with `sudo apt install libopengl0`.
This library can be missing even if `libgl1` is installed. Launch the game
again without rerunning the demo installer.

## It will not start: "Couldn't create gl context" or "Required GL 4.3 shader functions not found"

Hexenwail needs OpenGL 4.3. A missing or incompatible driver can also give
**No matching GL pixel format available**. Update the graphics driver first.
Some virtual machines, remote desktops and older laptops lack the required
OpenGL support. Try the [browser version](https://hexenwail.github.io/hexenwail/),
which needs only WebGL2, or an engine with an older renderer such as uHexen2.

## Black screen, or the wrong monitor mode

If you just tested a [new window size](/play/configuration/#try-a-size-with-a-five-second-countdown)
with `vid_test`, leave the keyboard alone. The confirmation prompt times
out five seconds **after** the video restart, then restores the previous
size. **APPLY CHANGES** in the menu has no such timer.

If the screen stays black, close the game and restart it in a small window.
Use the command for your **ZIP**:

**Windows:** Open the folder containing `hexenwail.exe` in File Explorer.
Type `cmd` in the address bar, press **Enter**, then run:

```bat
hexenwail.exe -window -width 800 -height 600
```

**Linux:** Open a terminal in the unpack folder containing `linux-x86_64`
and your `data1` folder. Run:

```sh
./linux-x86_64/bin/hexenwail -window -width 800 -height 600
```

These options override the saved startup mode and size. `-window` alone
keeps the saved size. Remove `-fullscreen`, `-f` and `-borderless` from
any shortcut you use for recovery: they take precedence over `-window`
regardless of order.

**Wrong monitor?** Move the window to the screen you want using your
desktop's window controls. There's no monitor selector in **Options →
Display**. Try switching directly from *Windowed* to *Borderless* there
to fill that screen without changing its resolution.

Once you have a working picture, [choose a mode and apply it](/play/configuration/#video),
quit normally and launch again without the recovery options. If the game
reports an OpenGL error instead, changing the window size won't fix the driver.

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
