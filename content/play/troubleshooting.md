---
title: "Troubleshooting"
description: "The modern equivalent of the old glide2x.dll FAQ entry."
weight: 60
updated: "2026-12-13"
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

## No music

A new Hexen II install starts with *Music Volume* at zero: Raven's `default.cfg` sets it
that way. Raise it in **Options → Sound**, and check that *Music Type* is ALL CODECS. Every
release brings its own MIDI synthesizer, so there is nothing else to install; see
[audio setup](/play/configuration/#audio-read-this-first).

**Flatpak installed a long time ago?** A `.flatpak` bundle does not update itself, and the
earliest bundles shipped without a soundfont, so their MIDI music stays silent. The console
says so at startup (`FluidSynth: no soundfont found`). Install the current bundle from the
releases page the same way you installed the first one.

## The wrong music plays, or my CD rips are ignored

Usually the rips are in the wrong folder or still named `trackNN`. Portal of Praevus rips go
in `portals/music`, not `data1/music`. See [Music from your CDs](/play/music/#troubleshooting).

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
