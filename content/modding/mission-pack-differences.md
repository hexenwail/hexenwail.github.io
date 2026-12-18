---
title: "Mission pack differences"
description: "What Portal of Praevus adds for mappers: new classes, the MissionPack worldspawn flag, extra spawnflags, the Demoness, objectives, one progs.dat and the -portals switch."
weight: 45
updated: "2026-12-18"
verified: "2026-12-18"
verifiedAgainst: "Hexenwail commit 89787db8e (0.8.1.8): gamecode/hc/portals and gamecode/hc/h2 source, engine source, and h2ded 0.8.1.8 loading tibet1 from a mod folder with -portals and with -noportals. Entity lumps, models and textures of the retail Portal of Praevus pak3.pak (17 BSPs) against retail Hexen II pak0.pak and pak1.pak (39 BSPs), read with a Python script. No map was compiled or played for this article."
authors: ["Editor"]
entities: ["worldspawn", "trigger_objective", "func_train_mp", "func_door", "trigger_push", "trigger_monsterjump", "trigger_relay", "light_burner", "light_candle", "light_lantern", "light_newfire", "light_palace_torch", "monster_archer_ice", "func_button", "plaque", "trigger_hurt", "trigger_teleport"]
tags: ["mapping-academy", "portal-of-praevus"]
---

Portal of Praevus (the `portals` folder) is not a separate engine
format. Its maps are ordinary Hexen II BSPs, and the
[reference](/reference/) marks every class and spawnflag with the
editions that support it. This page collects the differences that change
how you build a map, and how you ship and test one.

## Ship and test a mission-pack map {#compatibility}

- **Install.** Put the BSP in `portals/maps/` or in your mod's `maps/`
  folder. Launch Hexenwail with `-portals +map yourmap`. `-missionpack`
  and `-h2mp` do the same. Hexenwail also adds `portals` when you pass
  `-game` or `-mod`, unless you also pass `-noportals`. The mission pack
  requires the registered Hexen II data.
- **Without the expansion**, classes that exist only in the mission pack
  have no spawn function, and the map loads without them. In our check
  with `-game popmap -noportals +map tibet1`, the base-game program
  printed `No spawn function for:` 82 times and dropped 44
  `light_burner`, 18 `monster_pentacles`, 13 `monster_archer_ice`,
  2 `obj_samurai`, 2 `obj_chinese_sign`, 2 `light_candle` and 1
  `obj_stalagmite1`. With `-portals`, the same map loaded the Raven
  1.12 program and printed no such lines.
- **One program.** Base Hexen II selects `progs2.dat` for ten maps through
  `maplist.txt` in `pak0.pak` ([how to keep that working in a mod](/modding/hexenc/#keep-the-second-program-in-play)).
  The retail `pak3.pak` holds no `maplist.txt`, and Hexenwail ignores a
  `maplist.txt` from a lower-priority folder than the `progs.dat` it
  found, so `data1`'s list doesn't apply under `portals/progs.dat`. A
  Portal of Praevus mod needs only one `progs.dat`, built from
  [`gamecode/hc/portals`](https://github.com/hexenwail/hexenwail/tree/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals).
- **Protocol.** If you force the old 1.11 network protocol, Hexenwail stops
  with `Old protocol request not compatible with the Mission Pack`.

## Set the MissionPack flag {#missionpack-flag}

All 17 Raven BSPs in `pak3.pak` set [`worldspawn`](/reference/worldspawn/)
`spawnflags` to `1`. The mission-pack code reads that bit
(`MISSIONPACK` in `constant.hc`) to choose the newer behaviour for older
classes. Set it too, or these entities behave as they do in base Hexen II:

| Class | With `spawnflags` `1` on worldspawn |
| --- | --- |
| [`func_train`](/reference/func_train/) | Becomes a [`func_train_mp`](/reference/func_train_mp/). Without the bit, a `func_train_mp` falls back to the old train. |
| [`func_door`](/reference/func_door/) and the other doors in `doors.hc` | Uses the mission-pack blocked routine. With `dmg` `-1`, a door doesn't hurt a living player it hits, and reverses unless its `wait` is negative. A door's touch field ignores monsters. |
| [`trigger_push`](/reference/trigger_push/) | A named push field waits for an input before it works, and an inactive field ([`trigger_activate`](/reference/trigger_activate/), `INACTIVE`) doesn't push. |
| [`trigger_monsterjump`](/reference/trigger_monsterjump/) | Fires its targets after a jump. With `spawnflags` `4` it waits for an input before it works. |
| [`trigger_relay`](/reference/trigger_relay/) | Remembers who activated it (`self.enemy = activator` in `trigger_relay_use`). |

The base-game source never reads this bit. Check each line in
[`doors.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/doors.hc),
[`plats.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/plats.hc),
and [`triggers.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/triggers.hc)
by searching for `MISSIONPACK`.

## New classes {#new-classes}

Raven's mission-pack source has 47 editor declarations (`QUAKED`
comments) that the base-game source lacks. The ones below appear in
the shipped BSPs. Counts are placements across all 17 maps, before
difficulty filtering.

### In the reference

| Class | Placed | Note |
| --- | --- | --- |
| [`trigger_objective`](/reference/trigger_objective/) | 127 | Adds or removes a line in the Objectives list ([exercise](/modding/getting-set-up/#objectives)). |
| [`light_candle`](/reference/light_candle/) | 332 | Mission pack only. |
| [`light_burner`](/reference/light_burner/) | 159 | Also in HexenWorld. |
| [`light_lantern`](/reference/light_lantern/) | 18 | Also in HexenWorld. |
| [`light_palace_torch`](/reference/light_palace_torch/) | 6 | Also in HexenWorld. |
| [`light_newfire`](/reference/light_newfire/) | 1 | Mission pack only. |
| [`monster_archer_ice`](/reference/monster_archer_ice/) | 152 | The archer's attacks with a different model. |
| [`func_train_mp`](/reference/func_train_mp/) | 26 | [Two-button lift exercise](/reference/func_train_mp/#make-a-two-button-lift). |

### Not yet in the reference

Until these get pages, read Raven's own notes above each class in the
linked file. Some notes are wrong: the reference pages for older classes
record several spawnflags that Raven described but never connected.

| Class | Placed | Source |
| --- | --- | --- |
| `monster_pentacles` | 66 | [`pentacles.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/pentacles.hc) |
| `monster_yakman` | 38 | [`yakman.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/yakman.hc) |
| `monster_weresnowleopard`, `monster_weretiger` | 10, 8 | [`mezzoman.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/mezzoman.hc) |
| `monster_buddha`, `teleport_buddha`, `buddha_trigger_endgame` | 1, 3, 1 | [`buddha.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/buddha.hc). All in `tibet10`, The Inner Sanctum of Praevus. |
| `monster_eidolon_weakling` | 1 | [`ph_eido.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/ph_eido.hc) |
| `func_monsterspawner_mp`, `func_monsterspawn_spot_mp` | 9, 3 | [`ai.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/ai.hc) |
| `weather_snow` | 25 | [`weather.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/weather.hc) |
| `trigger_deathtouch`, `trigger_stop`, `trigger_hub_intermission` | 2, 2, 1 | [`triggers.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/triggers.hc) |
| `fx_friction_change` | 2 | [`fx.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/fx.hc) |
| `air_bubbles` | 2 | [`misc.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/misc.hc) |
| 16 `obj_` props (snow piles and walls, skeletons, stalagmites, a samurai, Shiva, signs and lamps, statues, the talking door) | 143 | [`object.hc`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/gamecode/hc/portals/object.hc) |

Of the other declarations, `NATE_9000` is a developer test object placed
once, in the untitled `monsters` map. `fx_gravity_change`, `func_obstacle`,
`trigger_ani_event`, `trigger_rubble`, `trigger_sound_distance` and the
joke `Escargolon` are never placed. `miscellaneous_info` has a
declaration but no spawn function at all.

## New spawnflags on older classes {#spawnflags}

Many base-game classes gained options in the mission pack. The
[spawnflag tables](/reference/#spawn-filters) mark these rows **Portal
of Praevus**, and the decoder on each page shows which bits apply to
your edition. Examples:

- [`func_button`](/reference/func_button/) `TOGGLE` (`8`) waits at each
  end until it is used again.
- [`plaque`](/reference/plaque/) `no_line_of_sight` (`4`) and `not_solid`
  (`8`) make a walk-through sign.
- [`trigger_hurt`](/reference/trigger_hurt/) can hurt only players (`1`)
  or only monsters (`2`), and can start `INACTIVE` (`8`).
- [`trigger_teleport`](/reference/trigger_teleport/) `CHAOS` (`16`) sends
  the player to a spawn point, like a Chaos Device.
- Archers can start `FROZEN` (`64`), and stone, iron and bronze golems
  can start as a `STATUE` (`2`) until triggered.
- Barrels can hang until triggered (`DROP_USE`, `16`) and come back
  after breaking (`RESPAWN`, `32`).

## The Demoness {#demoness}

The fifth class, `playerclass 5`, is available only with the mission pack.
Hexenwail refuses it otherwise, and also when the running `progs.dat`
doesn't have the 1.12 definitions. There is no separate Demoness filter
for map placement. When the map loads in single player, the engine checks
the Demoness against the Necromancer's **not in** bit, `1024`. The
`SPAWNFLAG_NOT_DEMON` value `262144` exists in the source but is never
read. The [class pickup exercise](/modding/getting-set-up/#classes)
shows this in a running game.

## Objectives, strings and puzzle names {#text-files}

The mission pack has its own loose text files in `portals/`:

- **`infolist.txt`** holds the Objectives lines. Hold the Objectives key
  (`+infoplaque`) to see them. A [`trigger_objective`](/reference/trigger_objective/)
  `frags` value of `0` means line 1. The base game has no Objectives list.
- **`strings.txt`** has 562 lines; `data1`'s has 409. All but 8 of the
  first 409 lines match: spelling fixes ("hieroglyphs"), the Temple of
  Set renamed the Temple of Nefertum, and two lines with different
  text. Raven's mission-pack [`worldspawn`](/reference/worldspawn/)
  `message` values (465 to 492) and 39 of its 41 [plaque](/reference/plaque/)
  messages use the added lines. Played in the base game, those numbers
  have no text.
- **`puzzles.txt`** names the mission pack's puzzle items, as `data1`'s
  copy in `pak0.pak` does for the base game.

## Models, textures, sounds and music {#assets}

`pak3.pak` holds 108 models, 16 sprites, 63 sounds, 10 MIDI songs and
29 graphics. 32 of the models replace base-game files with the same name,
including the four original player models, most weapon models,
`imp.mdl`, `fangel.mdl` and the three golems. All 32 differ from the base copies, and with
`portals` on the search path the mission-pack copy wins.

100 of the 108 models use the newer `RAPO` format (version 50). It keeps
texture coordinates in their own list, which each triangle indexes
separately from its vertices. The base
game uses only the older `IDPO` format (version 6), with the same layout
as Quake's. Hexenwail loads both in either game.

There is no texture WAD in the mission pack. The textures are inside
the 17 BSPs. They use 568 texture names, and 346 of those don't appear
in any base-game BSP. The same [BSP texture recovery](/modding/getting-set-up/#bsp-textures)
steps used for your own map can extract them from a BSP you have pulled
out of your own `pak3.pak`. We checked only the names, not the
extraction, for this article.
