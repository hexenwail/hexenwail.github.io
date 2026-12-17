---
title: "First-run configuration"
description: "Resolution, FOV, mouse, and the audio setup that everyone gets stuck on."
weight: 30
updated: "2026-12-17"
verified: "2026-12-11"
---

Everything here is in the menus. The console commands are given too, for a config file or
for when a menu is not where you expect it. Open the console with the `~` key.

The cvar names and defaults below are Hexenwail's, checked against its source. Other
engines share most of them, not all.

## Audio: read this first

Hexen II's music is MIDI. A modern computer has no hardware synthesizer, so an engine needs
a software one plus a *soundfont* (the instrument samples) to play it. Without one the game
runs in silence, and many new players conclude it is broken. It is not.

**In Hexenwail there is no synthesizer or soundfont to set up.** Every release brings its
own:

| Release | How the music plays |
|---|---|
| Windows ZIP | Windows' own MIDI synth; no soundfont needed |
| Linux ZIP, AppImage | FluidSynth with a bundled soundfont (TimGM6mb) |
| Flatpak | FluidSynth with a bundled soundfont |
| Browser | a bundled soundfont |

In **Options → Sound**, set *Music Type* to **ALL CODECS** and check that
*Music Volume* is above zero. For just the original MIDI, pick **MIDI ONLY**.
The free demo has its own `data1/default.cfg` and can start on **CD ONLY**
even with the volume up. In the full game, Raven's original settings put
the volume at zero for Hexen II and at 1 for Portal of Praevus.

```
bgmtype midi
bgm_extmusic 1
bgmvolume 1
```

On Linux, to use a better soundfont than the small bundled one, put any General MIDI `.sf2`
(or compressed `.sf3`) file next to the executable as `soundfont.sf2`, or name it directly.
(Windows plays MIDI through its own synth, which takes no soundfont.)

```
snd_soundfont "/path/to/YourFont.sf2"
```

That takes effect at once, and is remembered. The engine otherwise looks for a soundfont in
this order: `snd_soundfont`, `soundfont.sf2`/`.sf3` beside the executable, the same in your
Hexen II folder and its `data1`, then the usual system locations.

**CD audio.** Only the Linux and BSD builds can play the audio tracks straight off a CD
(Music Type CD ONLY); the Windows and browser builds cannot. Every build plays rips of them. Name each
rip after the song it is (`casa1.ogg`, `tulku1.ogg`, …), not its track number, and put the
Hexen II ones in `data1/music/` and the Portal of Praevus ones in `portals/music/`. The
[Music page](/play/music/) has the rename tables, the formats, and what to do when the wrong
music plays.

## Video

**Options → Display** has a *Preset* row: pick one and every picture setting follows it.
*Clean* is a sharp native-resolution look; the others go from lo-fi to everything on. The
same menu sets *Window Mode*, *Resolution*, *VSync* and the *FPS Limit*, and **Display →
Rendering** has *Render Scale*.

```
vid_width 2560
vid_height 1440
vid_fullscreen 1
vid_vsync 1          // 0 off, 1 on, -1 adaptive
host_maxfps 144      // default 72
r_scale 1            // render scale; below 1 renders at lower resolution
```

**Field of view** is under **Options → Game**. The default is 90; the allowed range is 10 to
170.

```
fov 100
```

**Brightness** is the first row after *Preset* in **Options → Display**.

```
gamma 1              // lower is brighter
contrast 1
```

## Keyboard

The free demo starts with arrow keys, not WASD. **Up** and **Down** move
forward and back, **Left** and **Right** turn, **Ctrl** or the left mouse
button attacks, **/** jumps and **Space** crouches.

To change a key, open **Options → Key Setup**, select an action, press
**Enter**, then press the new key. For WASD, assign **Walk Forward** to W,
**Backpedal** to S and **Step Left** and **Step Right** to A and D.
Use the mouse to turn.

## Mouse

Out of the box Hexenwail behaves like the 1997 game: the mouse turns but does not look up and
down. Turn on **Options → Game → Mouse Look**, which is the setting most players want.

```
freelook 1           // mouse look; default 0
sensitivity 3        // the default; Mouse Speed in Options → Game
m_filter 0           // turn off mouse smoothing (on by default)
```

Raw mouse input is on by default (`m_rawinput 1`), so the operating system's pointer
acceleration does not apply in game.
