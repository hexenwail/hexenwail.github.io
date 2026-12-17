---
title: "Troubleshooting"
description: "Recover missing saves and fix startup errors, missing game files, sound, display and mouse problems in Hexenwail."
weight: 60
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.6 on Linux: log locations and version banner; Linux ZIP with retail Hexen II and the free demo: F6 and F9, recording Blackmarsh and replaying after restart; retail: missing replay, quicksave overwrite, restart and missing-save recovery, save, load and restore into a fresh user directory, Bundled vs Pak on demo1, level change and save reload; jsHexen2 on demo1 with and without -portals. 0.8.1.4 on Linux: mouse bindings and OpenGL startup log; Linux ZIP with Portal of Praevus, FluidSynth and SDL disk output for audio. Window recovery: 0.8.1.3 Linux ZIP with the free demo. No native Windows test."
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
  Don't use that file. The [helper](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/scripts/get_demo.ps1)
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

### Why is the game running different gamecode? {#gamecode}

In a single-player level, open **Options → Game**. **Gamecode from** is
where you want the next new game to look. **Gamecode loaded** at the bottom
shows what's running now. In [qconsole.log](#startup-log), find the last
`Gamecode:` line. The path after `from` identifies the file; the name after
`--` matches **Gamecode loaded**. The line needn't repeat on every map.

**Compare with Raven's original Hexen II** (retail, no mod or expansion):

1. [Save in an unused slot](#desktop-saves) and note the current settings.
   Don't overwrite your campaign during the test.
2. On **Gamecode from**, use the arrow keys to select **Pak** instead
   of **Bundled**. On the tested install, **Pak** meant `sv_gamecode 0`
   and the log pointed to `data1/PROGS.DAT`, not a pak.
3. Return to play, open the console with `~` and enter `map demo1`.
   This starts a **new game** in Blackmarsh. Check for **Raven 1.11**.
   [Changing levels or reloading a save](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/engine/hexen2/host_cmd.c#L366-L372)
   in the running game didn't switch the code.
4. Select **Bundled** again and repeat `map demo1`. Check for
   `hexenwail-2026-12-17` (0.8.1.6 Linux ZIP) before reloading a bundled save.

**Selected jsHexen2 but still see Hexenwail?** In `data1`, the log said
`running the bundled Updated copy`. With Portal of Praevus installed,
launching with `-portals` and the same selection gave `jsHexen2+ 1.0.0`
even on `demo1`.

## Save, load or recover a missing game on desktop {#desktop-saves}

In a single-player level, press **F2**, choose **Unused Slot** with the
arrow keys and press **Enter**. To load, press **F3**, select the map and
date, then press **Enter**. These are the default keys. If you used
`save castle` in the console, type `load castle` there instead. Named
saves don't appear in the numbered slots.

**Empty list?** Check that you're using the same account, game or mod
and any `-userdir` you used before. Look for `userdir is:` in the
[startup log](#startup-log). Under that folder, the first slot is
`data1/s0/` for Hexen II or `portals/s0/` for Portal of Praevus.
For a mod, check its [own save folder](/play/installing-mods/#where-your-saves-go).

**Back up and restore:** Quit the game. Copy the **whole slot folder**
to a safe place, including `info.dat` and every `.gip` file. To restore,
copy it back under the matching game folder with the game closed. If
`s0` already exists, move it somewhere safe first. Check for
`s0/info.dat`, not `s0/s0/info.dat`. Restart, load with **F3** and check
your progress before discarding any copies.

### How do I quicksave and quickload? {#quick-save}

In single player, press **F6** to quicksave. Each press replaces the
previous quicksave without asking. In the base game it's `data1/quick/`
under your user directory. Your **F2** slots stay intact. You won't see
the quicksave in the **F3** list.
Press **F9** to load it, even from the main menu after a restart.

**Save before trying F9.** If there's no quicksave, **F9** ends the
current game and leaves you at the console with `couldn't open savefile`.
Press **Esc**, then **F3** to load a numbered save instead.

Keys changed? In a level, open the console with `~` and enter `bind F6`
and `bind F9` separately to check them. The defaults run `save quick`
and `load quick` in both the full game and the demo.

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
[0.8.1.6 Linux ZIP](/files/#hexenwail-linux) or
[AppImage](/files/#hexenwail-appimage). These builds target glibc 2.41
(Debian 13), so you can keep your existing game data.

For older systems, use the [browser version](https://hexenwail.github.io/hexenwail/)
or the [Flatpak](/play/engines/#linux). With Flatpak installed and Flathub configured
for the runtime, download the [Flatpak bundle](/files/#hexenwail-flatpak) and run
these commands in your download folder (adjust the version if necessary):

```sh
flatpak install --user ./hexenwail-0.8.1.6.flatpak
flatpak run io.github.hexenwail.hexenwail
```

For the demo, choose **Download demo** when prompted. If the launcher
doesn't offer it, [install the demo by hand](/play/get-the-game/#install-the-demo-by-hand).
For a manual install or the full game, put the complete `data1` folder
under `~/.var/app/io.github.hexenwail.hexenwail/.hexen2/` before launching.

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

### Windows: `glCompressedTexImage2D not found in GL library` {#gl-library}

On an older build, try the [current Windows ZIP](/files/#hexenwail) first.
If you added `-gllibrary`, remove it and its filename for this test.
If you're on Remote Desktop, try the same installation at the PC itself.

Read the **first line** of the error and the `GL_VERSION`, `GL_VENDOR`
and `GL_RENDERER` lines in the dialog or [startup log](#startup-log).

- **The OpenGL context is too old**: the driver in this session supplied
  less than OpenGL 4.3. Check which GPU the renderer line actually names.
- **4.3 or newer, but a function is missing**: the version check passed.
  Record the exact function name. The message alone doesn't tell you
  that the GPU is too old. Don't download a replacement `opengl32.dll`.
- **Couldn't create gl context**: there may be no version lines yet.
  Save the full error, including the text after the colon.

For [the Windows startup report](https://github.com/hexenwail/hexenwail/issues/833),
include the game build, GPU driver version, those lines and whether the
session was local, remote or in a virtual machine.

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

### Right or middle mouse button does nothing {#mouse-buttons}

1. Check [Key Setup](/play/configuration/#mouse) on a current build.
   In a level, type `bind mouse2` and `bind mouse3` in the console.
   If either says **is not bound**, assign it before testing. Use
   `bind2 mouse2` or `bind2 mouse3` to check double-tap actions separately.
2. If the binding looks right, type `in_debugkeys 1`, close the console
   and click each button once in the game. Reopen the console and type
   `in_debugkeys 0` right away. **The trace includes typed text.**
3. In the [startup log](#startup-log), search for `mouse button`.
   Look for `mouse button 3 -> MOUSE2` (right) and
   `mouse button 2 -> MOUSE3` (middle). The numbers are supposed to differ.
   No lines? Check that the game window has focus. If the press shows
   `captured 0` during play, the game didn't have the mouse.

For [the Windows button report](https://github.com/hexenwail/hexenwail/issues/856),
share only the two binding results and the `mouse button` lines after
checking them for private information. Don't upload the whole trace.

## A crash, or something that looks wrong

**Copy the [startup log](#startup-log) before restarting.** Check whether
it still happens on the [latest release](https://github.com/hexenwail/hexenwail/releases/latest), then
[search existing reports](https://github.com/hexenwail/hexenwail/issues?q=is%3Aissue)
for the error or map name. Add details to a matching report rather than
opening a second one.

For a new report, choose the form that fits:

- [Crash, freeze or failure to start](https://github.com/hexenwail/hexenwail/issues/new?template=02_crash_report.yml):
  include the last lines of the log and the last version that worked, if known.
- [Mod or map compatibility](https://github.com/hexenwail/hexenwail/issues/new?template=03_mod_compatibility.yml):
  give the mod version, how you launched it, where to stand and what to
  trigger. Say which other engine runs it correctly.
- [Bug report](https://github.com/hexenwail/hexenwail/issues/new?template=01_bug_report.yml)
  for graphics, sound, controls or gameplay: describe what you expected,
  what happened and how often.

Include the Hexenwail version (type `version` in the console or look for
`Hexenwail` just below `Command line:` in `qconsole.log`), operating system and steps to reproduce.
Not sure it's a bug? Ask in the [Hexen II Discord](/community/#hexen-ii-discord).

### Where is the startup log? {#startup-log}

Look for `qconsole.log` in the [parent directory for saves](/play/installing-mods/#where-your-saves-go),
not inside a save slot. On Linux, if you started with `-userdir`, look in
that directory instead. **Copy it before launching again**: the next run
replaces it. If the game is still running, `condump` saves the current
console text separately. **Reports are public.** Remove private paths,
addresses, passwords, private launch arguments and typed text from the
copy you share. Don't attach the game data.

### Record a single-player demo for a bug report {#record-demo}

A `.dem` replays your route in Hexenwail. It's not a video: for a graphics
problem, include a screenshot of what you saw too. **F12** takes one
with the default controls.

1. **[Save your game](#desktop-saves) first.** Recording starts a new
   game. Playback ends the current one even if the file is missing.
   Pick an unused name: recording again under the same name
   [overwrites the file without asking](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/engine/hexen2/cl_demo.c#L840-L855).
2. In a level, open the console with `~` and enter `record marsh01 demo1`.
   This starts Blackmarsh in either the full game or Raven's free demo.
   Leave out the map name and you'll get `already connected to server`,
   even in single player.
3. Reproduce the problem, or just walk to the statue and turn for a test.
   Enter `stop` in the console and check for `Completed demo`. Find the
   full path after `recording to` in the [log](#startup-log). For the base
   game it's `data1/marsh01.dem` under your user directory.
4. Check the replay with `playdemo marsh01` in the console, or launch
   Hexenwail with `+playdemo marsh01` after quitting. Press **Space** to
   pause or resume. To end playback early, enter `stopdemo` in the console.

**`couldn't open marsh01.dem`?** Check the name and user directory.
Messages about `marsh01start.cfg` and `marsh01end.cfg` are harmless:
those files are optional.

Share the `.dem`, not the game files. Say when to look and give the
map, game or mod and Hexenwail version so the viewer can match your setup.
