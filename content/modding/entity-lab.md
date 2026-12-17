---
title: "Testing entities that Raven's maps don't use"
description: "Build a two-room test map and distinguish an editor entry from a working spawn function."
weight: 85
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "ericw-tools 2.0.0-alpha11, Hexenwail h2ded 0.8.1 on Linux (map load and entity list), retail Raven 1.11 progs.dat"
authors: ["Editor"]
entities: ["info_intermission", "obj_chest3", "obj_hedge1", "obj_hedge2", "obj_hedge3", "obj_playerhead_necromancer", "monster_imp_lord", "art_summon", "obj_ice", "trap_shooter", "trap_spikeshooter_spray", "misc_fireball", "func_door", "func_rotating_movechain", "monster_medusa_red", "monster_raven", "obj_corpse1", "func_door_smashing", "art_sword_and_crown", "misc_noisemaker", "sound_maker", "weather_dust", "fx_colorbeam_start", "fx_colorbeam_end", "weather_lightning_start", "weather_lightning_end"]
tags: ["entities", "testing"]
---

An empty list of shipped maps can mean two different things: a working class
that Raven never placed, or a name the editor still knows after the game
stopped supporting it. Try both cases without changing your own level.

## Build the gallery

Save [gallery.map](/modding/entity-lab/gallery.map) and the starter
[room.wad](/modding/getting-set-up/room.wad) together. You may edit and reuse
this example. Use the [starter tool setup](/modding/getting-set-up/), then run:

```sh
qbsp -hexen2 gallery.map
vis gallery.bsp
light -extra4 gallery.bsp
```

Copy `gallery.bsp` to `data1/maps/` and launch the retail base game with
`-noportals +playerclass 1 +map gallery`. For a quiet look at the room use
`god` in the console. Try `edicts` to see what actually spawned. Look for
`ice`, `fireball` and `door` as well as the names in the editor: some spawn
functions rename their entities. An `info_intermission` point isn't a second
player start or a visible camera model.

## Try one change at a time

- **South room, left.** Compare the three hedge shapes against the same wall.
  The chest on legs and the necromancer's head are separate objects. Swap the
  `obj_hedge2` classname for `obj_hedge3` and rebuild without moving its origin.
- **Ahead.** The imp lord here is a statue (`gargoyle`, `wait -1`). Pick up
  `art_summon` and use it in open space for a fighting ally. A bare monster
  placement would lack the summoner and time limit.
- **Right.** Cross the ice between shots. Set `wait` to `10` on both launchers
  to separate the straight shot from the spray. Move the spray muzzle south
  and compare the headings. The lava ball in the corner has its own timer.
- **Center door.** The narrow rotating brush follows the rising door. They
  share `netname`, not `targetname`. Keep the parent first in the map file:
  the follower looks up its owner at spawn. Set `avelocity` to `0 0 0` to
  isolate the motion inherited from the door.
- **North room.** The raven and corpse are on the left. On the right, the
  red medusa's name doesn't select a red skin. Compare it with `skin` set to
  `1` instead of assuming a different monster spawned.

## When a name survives but the code doesn't

Search for the classname in the [Hexen II source](https://github.com/hexenwail/hexenwail/tree/master/gamecode/hc/h2).
The `QUAKED` comment describes the editor. Look **past** that comment for a
spawn function outside `/* … */`. These six base-game declarations aren't
working placements, so the gallery deliberately leaves them out:

- `func_door_smashing`: use the gallery's `func_door` and set `dmg` for a
  blocked door. The commented implementation isn't a second kind of mover.
- `art_sword_and_crown`: for an inventory pickup, try the gallery's
  `art_summon`. It won't implement the missing artifact's effect.
- `misc_noisemaker`: add a `sound_maker` with `soundtype 1` and `targetname
  bell`, then set the door's `target` to `bell` for a triggered sound.
- `weather_dust`, `fx_colorbeam_start` and `fx_colorbeam_end`: the expansion
  has separate implementations. For a base-game test of two endpoints use
  [weather lightning](/reference/weather_lightning_start/) and
  [its destination](/reference/weather_lightning_end/), not the colour beam.

If you try a disabled name on a copy of the map, check the console for a
missing spawn function. A successful BSP compile alone doesn't test game code.
