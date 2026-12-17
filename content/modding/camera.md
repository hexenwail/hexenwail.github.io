---
title: "Show the player where to look"
description: "Aim a spotlight and a four-second camera shot at the same patch of floor, using two different kinds of marker."
weight: 100
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1 on Linux, retail Hexen II and Portal of Praevus, ericw-tools 2.0.0-alpha11"
authors: ["Editor"]
entities: ["camera_remote", "target_null", "info_null", "light", "trigger_once", "info_player_start"]
tags: ["no-coding", "lighting"]
---

A switch opens a passage behind the player. How do you show them what changed?
Try a short cutaway. In this room you'll light a patch of floor, then show it
from above when the player crosses a hidden line.

## Try the shot

Save [focus.map](/modding/camera/focus.map) and
[room.wad](/modding/getting-set-up/room.wad) together. Use the tools from
[Getting set up](/modding/getting-set-up/) in that folder:

```sh
qbsp -hexen2 focus.map
vis focus.bsp
light -extra4 focus.bsp
```

- **Hexen II:** put `focus.bsp` in `data1/maps/` and launch with
  `-noportals +map focus`.
- **Portal of Praevus:** put it in `portals/maps/` and launch with
  `-portals +playerclass 1 +map focus`. This selects the Paladin before the
  map loads. Press **Esc** if the menu opens over the room.

From the starting position, walk straight ahead. The weapon drops out of view
and you look down at the pool of light. Four seconds later you're looking
through the player's eyes again. Cross the line a second time and nothing
happens. Use `map focus` in the console to reset the test.

## Rebuild it in the starter room

Keep the `info_player_start` facing north. Set the existing light's brightness
to `260` so the rest of the room is dimmer than the spot.

1. Add a `light` at `64 16 144`. Set `light` to `500`, `angle` to `36` and
   `target` to `beam`. Put an `info_null` at `64 16 8` with `targetname` set
   to `beam`. That's where the compiler aims the cone.
2. Add a `camera_remote` at `-96 96 128`. Name it `show_floor` using
   `targetname`. Set `target` to `focus` and `wait` to `4`.
3. Place a `target_null` at `64 16 8` and name it `focus`. The two markers
   coincide here. Hide one in the editor when selecting the other.
4. Draw a brush from `-112 48 0` to `112 64 96` across the north side of the
   room. Turn it into a `trigger_once` and set `target` to `show_floor`.
   The trigger calls the camera, not the point it looks at.

## Why two markers?

The light compiler reads `beam` **before play**. The game removes a plain
`info_null` at startup, but the light is already baked into the floor. A
camera looks up its target **after startup**, so it needs a point that stays.

Try moving just `focus` to `-64 -64 8`. Recompile and cross the trigger again.
The shot now looks away from the light. To move the beam instead, move `beam`
and rebuild the lighting. Raven used both techniques in
[castle4](/raven-maps/castle4/): two lights aim at `t9`, while camera `t19`
looks at `t33`.
