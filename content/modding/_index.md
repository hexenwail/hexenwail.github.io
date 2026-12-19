---
title: "Modding & Mapping"
description: "Map editing, BSP compilation and HexenC for Hexen II."
---

Look up [entity keys and spawnflags](/reference/), see how Raven used them
in [the original maps](/raven-maps/), or download
[editable map sources](/modding/getting-set-up/#source-maps).
For more mapping guides, see [Inky's Mapping Corner](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/).

The sections below follow the groups on
[Inky's Tips & Tricks](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks.html)
page. Each guide on this site says what it was tested against. Inky's
tutorials stay on his site; the dates shown are when he added them.

## Start here {#start}

1. [Set up TrenchBroom and ericw-tools](/modding/getting-set-up/), compile
   the practice room and [load it in the engine](/modding/getting-set-up/#loading-the-bsp).
2. When `qbsp` reports a leak, [find and repair it](/modding/fixing-leaks/).
   Inky's [Better call Mario!](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-leak.html)
   (2020-05-18) covers the same problem.

## Mapping tips, no coding {#no-code}

| Task | Exercise on this site | Inky's tutorial |
|---|---|---|
| Ladders and clip brushes | [Fix a ladder with clip brushes](/modding/getting-set-up/#ladders) | [Stairway to Heaven](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-ladder.html) (2020-05-19) |
| Rotating doors | [Move a door's hinge to the other side](/modding/getting-set-up/#hinge) | [Rotating doors](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-rotating-door.html) (2020-08-31) |
| Keep monsters out of an area | [Hold back a stone golem](/modding/getting-set-up/#monster-barrier) | [You shall not pass!](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-monsterclip.html) (2020-07-26) |
| Outdoor areas and water | [Turn the room into a courtyard](/modding/getting-set-up/#sky), [make a pool you can walk out of](/modding/getting-set-up/#water) | [Water, Air, Life.](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-outdoors.html) (2021-04-16) |
| Quake-style secrets | [Count two secrets to open a vault](/modding/getting-set-up/#secret-counter) | [Secrets a la Quake](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-secrets.html) (2020-04-28) |
| Objectives | [Show and clear an objective](/modding/getting-set-up/#objectives) | [Follow the Yellow Brick Road](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-objective.html) (2020-05-07) |
| Mission-pack trains with `func_train_mp` | [func_train_mp keys](/reference/func_train_mp/) | [Ticket to Ride](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-train.html) (2020-05-22) |
| Reward drops | [Make one barrel drop blue mana](/modding/hexenc/#reward-drop) (HexenC) | [Whoso pulleth out this sword of this stone](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-excalibur.html) (2022-01-08) |
| Intermission screen with text and a background image | | [Ending on a high note](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-intermission.html) (2020-05-06) |
| Map music | [Choose the room's music](/modding/getting-set-up/#map-music) | |

## Mapping tips with HexenC {#with-hexenc}

These change the game code, so you compile your own `progs.dat`. Start with
[Building progs.dat and progs2.dat](/modding/hexenc/).

| Task | Exercise on this site | Inky's tutorial |
|---|---|---|
| Model skins | [Swap a chest's model skin](/modding/getting-set-up/#model-skins) (no code) | [Fashionable debris](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-skin.html) (2020-05-10) |
| Armor bonuses | [Make a helmet repair up to 12 points](/modding/hexenc/#helmet-repairs) | [Armors Unmessed](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-armors.html) (2020-04-30) |
| Client effects on models | [Light one barrel in Blackmarsh](/modding/hexenc/#model-light) | [Pimp my model](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-pimp.html) (2021-12-29), effects Inky designed for Wheel of Karma |
| Events triggered with a delay | [Break two barrels with one punch](/modding/hexenc/#event-chain) | See [chains of events](#academy) below |
| Sounds | [Play a custom WAV when you jump](/modding/hexenc/#jump-sound) | |

## Mapping Academy {#academy}

Tutorials about native Hexen II features that are easy to overlook.

| Topic | On this site | Inky's tutorial |
|---|---|---|
| Hubs and puzzle pieces | [Hubs and puzzle pieces](/modding/hubs-and-puzzle-pieces/) | [Hubs not drubs](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-hub.html) (2021-02-20) |
| Chains of events | [trigger_relay](/reference/trigger_relay/), [trigger_counter](/reference/trigger_counter/) | [Unblock chains, part 1](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-chaining.html) (2021-04-12) and [part 2](http://earthday.free.fr/Inkys-Hexen-II-Mapping-Corner/mapping-tricks-chaining2.html) (2022-01-03) |
| Class-specific items | [Give each class a different pickup](/modding/getting-set-up/#classes) | |
| Portal of Praevus | [Mission pack differences](/modding/mission-pack-differences/) | |

## Assets {#assets}

- **Models and skins:** [the .mdl formats and a barrel reskin](/modding/models-and-skins/).
- **Textures and WADs:** [replace a wall texture without rebuilding](/modding/getting-set-up/#wall-texture)
  and [recover textures from a compiled BSP](/modding/getting-set-up/#bsp-textures).
- **`.lmp` pictures and fonts:** [open a Hexen II font or texture](/download/#lmp2pcx).
- **Sounds:** [add a WAV and play it from HexenC](/modding/hexenc/#jump-sound).
- **Music and MIDI:** [choose a map's track](/modding/getting-set-up/#map-music).
- **Expansion assets:** [what Portal of Praevus adds](/modding/mission-pack-differences/#assets).

## The old references {#old-references}

The hexenworld.com mapping pages are not rehosted here. [Old HexenWorld links](/moved/)
points each one to a current guide or an archived copy:
[the entity encyclopedia](/moved/#h2entities), [HexDev](/moved/#hexdev),
[Citadel](/moved/#citadel), [Workshop](/moved/#workshop),
[Mapper's Shrine II](/moved/#mappersshrine2), [the Stables' editing downloads](/moved/#stables/edit.htm)
and [Phoenikz's HexenC tips](/moved/#nikz/hexenc).

## All guides {#guides}
