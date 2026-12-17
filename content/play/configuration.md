---
title: "First-run configuration"
description: "Set up music, resolution, brightness and frame rate. Configure WASD, mouse look or a controller, and learn to select and use artifacts."
weight: 30
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Audio: Hexenwail 0.8.1.4 Linux ZIP, FluidSynth and SDL disk output for volume, mute and sample rate. Video: 0.8.1.3 Linux ZIP with the free demo. Startup settings: 0.8.1.6 Linux ZIP, retail FOV restarts and autoexec.cfg lookup in the demo, retail and Portal of Praevus. Controller: 0.8.1.6 on Linux with SDL virtual pads and an unmapped virtual stick, including a restart. Artifact keys and shortcuts: 0.8.1.6 on Linux with the free demo and retail Hexen II"
---

Start with the menus. To try a console command, open a level, press the
key below **Esc**, type the command and press **Enter**.

The cvar names and defaults below are Hexenwail's, checked against its source. Other
engines share most of them, not all.

## Audio: read this first

In **Options → Sound**, choose **ALL CODECS** for song-named rips with the original
MIDI as a fallback, **MIDI ONLY** for the original music or **MUSIC PACK** for
[numbered packs](/play/music/#music-pack). Raise **Music Volume** and set
**MIDI Volume** to **Same as Music**. For ALL CODECS with both at full volume:

```
bgmtype midi
bgm_extmusic 1
bgmvolume 1
midi_volume -1
```

To balance MIDI against rips, give **MIDI Volume** its own percentage, for example
`midi_volume 60`. It affects only MIDI, even if Music Volume is zero. Step left past
0% to link it again. **Sound Volume** (`volume`) controls effects. `mute` toggles
all three together. Saved zero levels stay silent at startup.

**Sample Rate** (`snd_mixspeed`, default 44100 Hz) takes effect after restarting
the game. Type `soundinfo` to check the active rate. For one launch, `-mixspeed`
overrides `-sndspeed`, which overrides the saved rate.
See [Game text and sound](https://github.com/hexenwail/hexenwail/blob/0.8.1.4/USAGE.md#game-text-and-sound).

**MIDI needs no extra setup in the downloads.**

| Release | How the music plays |
|---|---|
| Windows ZIP | Windows' own MIDI synth; no soundfont needed |
| Linux ZIP, AppImage | FluidSynth with a bundled soundfont (TimGM6mb) |
| Flatpak | FluidSynth with a bundled soundfont |
| Browser | built-in TiMidity player |

On Linux, to use a better soundfont than the small bundled one, put any General MIDI `.sf2`
(or compressed `.sf3`) file next to the executable as `soundfont.sf2` or `soundfont.sf3`, or name it directly.
(Windows plays MIDI through its own synth, which takes no soundfont.)

```
snd_soundfont "/path/to/YourFont.sf2"
```

That takes effect at once, and is remembered. The engine otherwise looks for a soundfont in
this order: `snd_soundfont`, `soundfont.sf2`/`.sf3` beside the executable, the same in your
Hexen II folder and its `data1`, then the usual system locations.

**CD audio.** Only the Linux and BSD builds can play the audio tracks straight off a CD
(Music Type CD ONLY). On Windows or in the browser, use rips instead. Put song-named
rips in `data1/music/` for Hexen II and `portals/music/` for Portal of Praevus.
See [Music from your CDs](/play/music/) for formats and track names, or add an
[optional startup song](/play/music/#startup-music).

## Video

For a full-screen picture at your desktop resolution, leave **Window Mode**
on **Borderless**. That's the default in the Windows and Linux downloads of
Hexenwail 0.8.1.3. If you can't see the menu, [start in a small window](/play/troubleshooting/#black-screen-or-the-wrong-monitor-mode).

### Change the window or resolution

1. Open **Options → Display**. Use **Up/Down** to select *Window Mode*
   and **Left/Right** to change it.
2. Choose **Windowed** for a movable window, **Borderless** to fill the
   desktop, or **Fullscreen** for an exclusive display mode.
3. For **Windowed** or **Fullscreen**, choose a size under *Resolution*.
   If the monitor doesn't offer that exclusive mode, the game can fall
   back to borderless. In **Borderless**, changing *Resolution* won't
   shrink the desktop picture. To reduce the work for your graphics card,
   lower *Render Scale* instead.
4. If **APPLY CHANGES** appears at the bottom, select it and press **Enter**.
   A new resolution or a switch into or out of exclusive fullscreen needs
   this step. Switching directly between *Windowed* and *Borderless* normally
   takes effect immediately.

**There's no countdown after APPLY CHANGES.** To discard a pending selection,
press **Esc** to leave Display before applying it. This doesn't undo changes
you can already see.

### Try a size with a five-second countdown

From a working **Windowed** mode, try a different window size in the console,
one line at a time:

```
vid_width 1280
vid_height 720
vid_test
```

At **Keep this video mode?**, press **Y** to keep the size or **N** to
restore the old one. If you can't see the prompt, don't press anything.
The five seconds start **after** the video restart, which can itself take
a few seconds. Use this for a **size change only**: changing just the fullscreen setting
can skip the prompt. `vid_restart` applies pending settings without asking.

### Tune the picture and frame rate

- **Too dark?** In **Options → Display → Brightness**, press **Right**.
  The number goes *down* as the picture gets brighter. The slider runs
  from 1 to 0.3. The demo starts at `gamma 0.75`; try `gamma 0.7` for
  one step brighter. **Contrast** is separate
  (`contrast 1` by default, up to 2 on the slider).
- **View too narrow?** Under **Options → Game → Field of View**, try
  `fov 100` instead of the default 90. The slider covers 60–130°; the
  console allows 10–170°. The game already widens the view on widescreens
  (`fov_adapt 1`). Unlike brightness, `fov` isn't saved automatically.
  [Keep your FOV after a restart](#startup-settings).
- **Blurry or slow?** Choose a *Preset* first, since it can change
  **Display → Rendering → Render Scale**. Pick **Native** (`r_scale 1`,
  the default) for a sharp picture. Try **75%** (`r_scale 0.75`) for
  better performance without shrinking the menus. The lowest setting is 25%.
- **Horizontal tearing?** In **Display**, switch **VSync** from *Off*
  (default, `vid_vsync 0`) to *On* (`1`). *Adaptive* (`-1`) falls back
  to *On* if the OpenGL driver doesn't support it.
- **Stuck at 72 FPS?** Turn on **Display → Show FPS** (`showfps 1`),
  then raise **FPS Limit** from 72 to match your display, for example
  `host_maxfps 144`. The menu offers 24, 30, 60, 72, 90, 120, 144 and
  *Unlimited* (`0`). Unlimited removes this cap, not VSync.

## Keep settings after a restart {#startup-settings}

On the Linux ZIP, `fov 100` lasts until you quit. To run it at every
launch, put it in `autoexec.cfg`, which runs **after** `config.cfg`.

1. Find `userdir is:` in the [startup log](/play/troubleshooting/#startup-log).
   Quit the game. For retail Hexen II or the free demo, open
   `data1/autoexec.cfg` under that folder. For example, if the log says
   `/home/sam/.local/share/hexen2`, use
   `/home/sam/.local/share/hexen2/data1/autoexec.cfg`.
2. If the file exists, back it up and keep its other commands. Otherwise
   create a plain text file. Add `fov 100` on its own line at the end.
   Leave `config.cfg` alone.
3. Restart, open a level and type just `fov` in the console. Look for
   `"fov" is "100"`. To undo, quit, remove only the line you added and
   restart. With no other FOV commands, `fov` should report `90` again.

**Still at 90?** Check the log for `execing autoexec.cfg`. If it says
`couldn't exec autoexec.cfg`, check the folder and exact lowercase name
(`autoexec.cfg`, not `autoexec.cfg.txt`). For **Portal of Praevus**,
`portals/autoexec.cfg` takes priority over `data1/autoexec.cfg`. If both
exist, only the first runs.

## Keyboard

The free demo starts with arrow keys, not WASD. **Up** and **Down** move
forward and back, **Left** and **Right** turn, **Ctrl** or the left mouse
button attacks, **/** jumps and **Space** crouches.

To change a key, open **Options → Key Setup**, select an action, press
**Enter**, then press the new key. For WASD, assign **Walk Forward** to W,
**Backpedal** to S and **Step Left** and **Step Right** to A and D.
Use the mouse to turn.

### Use an artifact

These keys are for carried artifacts, not puzzle pieces. With an empty
inventory, the brackets won't bring anything up.

1. After picking up an artifact, tap `[` or `]` once to show the row above
   the status bar. The first tap **shows** the selection without moving it.
2. Tap `[` to move left or `]` to move right. Look for the marker above the
   icon. The centre of the status bar shows your choice and how many you have.
3. Press **Enter** once to use it, even with the row open. To save it for
   later, wait four seconds or use `invoff` to hide the row immediately.
   Neither spends the item. **Enter** still works with the row closed.

**Did it work?** Check the count, not just whether the row closed. A purple
**Quartz Flask** restores up to 25 health. At full health, **Enter** closes
the row but leaves the flask in your inventory.

**Restore a key.** In the console, `bind [`, `bind ]` and `bind enter`
show the current actions. The defaults are `invleft`, `invright` and
`invuse`, respectively. If Enter is unbound, type `bind enter invuse`.
If it already does something you want to keep, check a spare key with
`bind v` and use `bind v invuse` only if V is free.

**Use a specific item directly.** Check `bind v` first. If V is free, choose
**one** shortcut: `bind v "impulse 101"` for a Quartz Flask or
`bind v "impulse 105"` for a Tome of Power. Close the console and press
**V** to use it without changing your selection. “You do not possess this
item” means the shortcut worked but you aren't carrying one. To undo,
`unbind v` frees the key again. For other items, look for the **Inv:**
actions in **Options → Key Setup**.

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

**Right-click is `MOUSE2`; pressing the wheel is `MOUSE3`.** In
**Options → Key Setup**, select the action with the arrow keys, press
**Enter**, then click the button. If the action already has two keys,
Enter clears them first. **Tab** switches between normal and double-tap
bindings.

To check the result, open the console in a level and type `bind mouse2`
or `bind mouse3` without a command. For example, `bind mouse2 +jump`
assigns right-click to **Jump / Swim Up**. It replaces the button's old
action, so note that first. [Button still not working?](/play/troubleshooting/#mouse-buttons)

## Controller

Plug in your pad, even after launch. Under **Options → Controller**, leave
**Gamepad Enabled** on (`gamepad 1`) and use **Left/Right** on **Device** to
choose a pad by name. By default the left stick moves and the right stick
looks around.

**Device says “none”?** If you started with `-nojoy` or `-nogamepad`, remove
that option and restart. Otherwise check `joy_device` in the console.
`-1` tells Hexenwail not to open a mapped pad, even if you reconnect it.
With Gamepad Enabled on, use `joy_device 0` for the first pad or `joy_device 1`
for the second. These are positions in the connected list, not permanent IDs.

**Change a button.** On an SDL-mapped pad, `GP_A` means the bottom face
button, regardless of its label. Type `bind GP_A` and note the old action.
To make it select the next weapon, quote the whole command and check it:

```
bind GP_A "impulse 10"
bind GP_A
```

Bindings and device settings survive a normal quit. To undo, bind the old
action again (`bind GP_A +jump` for the default), or use `unbind GP_A` if
it was unbound.

**Unmapped joystick?** `joystick 1` opens the first unmapped stick alongside
the pad. It doesn't turn a mapped pad into a raw joystick. To identify a
button, type `in_debugkeys 1`, press the button, then type `in_debugkeys 0`
right away. **The trace includes typed text.** In the [startup log](/play/troubleshooting/#startup-log),
look for `joystick -> JOY1` or a similar line. Use that button name instead
of `GP_A` above. `joystick 0` releases the stick. See
[Controls](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/USAGE.md#controls)
for hat and axis setup.
