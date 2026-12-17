---
title: "A spider ambush"
description: "Make a spider wait on a wall until the player steps across an invisible line. Includes a complete practice map."
weight: 70
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1 on Linux, retail Hexen II and ericw-tools 2.0.0-alpha11"
authors: ["Editor"]
entities: ["monster_spider_yellow_small", "trigger_once", "info_player_start", "light"]
tags: ["no-coding", "mapping-academy"]
---

In [Blackmarsh](/raven-maps/demo1/), some spiders watch for prey and others wait for a signal. Build the second kind in the [starter room](/modding/getting-set-up/). You'll need just two new entities and no HexenC.

To try the finished room first, save [ambush.map](/modding/spider-ambush/ambush.map) and [room.wad](/modding/getting-set-up/room.wad) in the same folder and skip to **Run the ambush**.

## Hang the spider

Open `mymap.map` in TrenchBroom and save a copy as `ambush.map`. Leave the light and player start in place. The player faces north, toward the wall at `y = 128`.

Add a [small yellow spider](/reference/monster_spider_yellow_small/) as a point entity. Set these properties:

| Key | Value | Why |
| --- | --- | --- |
| `origin` | `0 98 64` | Above eye level, 30 units in front of the wall. |
| `angle` | `270` | Face south, away from the wall. |
| `spawnflags` | `32` | Check **ONWALL**. No other flags are needed. |
| `targetname` | `wake_spider` | Wait for this signal instead of looking for the player. |

Why 30 units? At startup the spider backs up 22 units, leaving its origin 8 units from the wall. Placing it only 8 units away in the editor would put it inside the wall.

## Give the player a trip line

Set the grid to 8. Draw a box from `-96 56 0` to `96 72 80` using the `floor` texture. With just that brush selected, turn it into a [trigger_once](/reference/trigger_once/) brush entity. Set its **target** to `wake_spider`. Leave `angle` unset so the player can cross from either direction.

The brush should span most of the room, between the player and the spider. It's invisible in the game. If you see a solid step, the brush still belongs to the world.

## Run the ambush

Save and run these commands in the folder containing both files:

```sh
qbsp -hexen2 ambush.map
vis ambush.bsp
light -extra4 ambush.bsp
```

Copy `ambush.bsp` into `data1/maps/`. Launch Hexenwail with `-noportals +map ambush`, or enter `map ambush` in the console during a Hexen II game.

1. Stand still. The spider should stay on the wall even though you're in plain sight. Don't shoot it: damage can knock it loose.
2. Walk straight forward. As you touch the trigger, the spider should spring at you.
3. Reload with `map ambush` to reset the one-shot trigger.

For a different encounter, remove the spider's `targetname` and delete the trigger brush. Compile and copy the map again. Now the spider can attack as soon as it spots you. The **AMBUSH** checkbox alone won't make it wait for a signal.
