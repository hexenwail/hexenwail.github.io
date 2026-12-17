---
title: "A secret room behind two walls"
description: "Make one brick panel slide away when struck and another passable from the start. Announce the discovery only when the player gets inside."
weight: 35
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.3 on Linux with retail Hexen II and ericw-tools 2.0.0-alpha11"
authors: ["Editor"]
entities: ["func_door_secret", "func_illusionary", "trigger_once", "art_torch", "info_player_start", "light", "worldspawn"]
tags: ["no-coding", "brush-entities"]
---

Look for bricks laid on end. The first patch hides a door; the second hides a passage. Use the same visual clue twice so the player knows where to experiment, even when hitting the second wall does nothing.

## Try the map

Save [twofaces.map](/modding/secret-room/twofaces.map) and [room.wad](/modding/getting-set-up/room.wad) together. These are editable practice files. If this is your first compile, follow [Getting set up](/modding/getting-set-up/) first. In the folder with the two files, run:

```sh
qbsp -hexen2 twofaces.map
vis twofaces.bsp
light -extra4 twofaces.bsp
```

Copy `twofaces.bsp` into `data1/maps/`. Start Hexenwail with `-noportals +map twofaces`, or enter `map twofaces` in the console during a Hexen II game.

1. Walk straight up to the vertical bricks. Touching them gives a secret-door hint but the panel still blocks you.
2. Strike the panel with your starting weapon. Stop moving and watch it sink into the wall, pause, then slide left. It stays open.
3. Walk through the next patch of vertical bricks **without attacking**. Keep going to get the secret-area message and collect the torch.
4. Back out to the start and walk in again. The door is still open and the discovery message does not repeat. Use `map twofaces` to reset everything.

## Build the two openings

Open the map in TrenchBroom as **Hexen 2**, format **Hexen2**. Work on a copy. In the top view, north is increasing `y`. The [player start](/reference/info_player_start/) at `0 -96 32` faces north (`angle` = `90`). A [light](/reference/light/) in each room lets you see the next clue.

Keep the outer box as solid [worldspawn](/reference/worldspawn/) brushes. Both partitions are **inside** it. Each has two solid sides and a lintel, leaving a gap 96 units wide and 112 high. Hide the middle panels in the editor: you should see a clear route through both openings. A solid brush behind either panel will block that route in the game.

To rebuild the panels, delete just those two entities. Set the grid to 8 and draw these boxes, one per opening:

| Panel | Minimum corner | Maximum corner |
| --- | --- | --- |
| Sliding door | `-48 0 0` | `48 16 112` |
| False wall | `-48 144 0` | `48 160 112` |

Use `wall` on both. Rotate the **texture** 90 degrees so the bricks stand upright. Don't rotate the brushes. Select one box at a time to make each a separate brush entity.

## Give the door room to move

Make the near box a [func_door_secret](/reference/func_door_secret/). Leave `targetname` empty so damage opens it. Set:

| Key | Value | What it controls |
| --- | --- | --- |
| `angle` | `180` | Point west, along the wall. This is the **second** move. |
| `t_width` | `24` | First, move north by the panel thickness plus 8. |
| `t_length` | `104` | Then move west by the opening width plus 8. |
| `spawnflags` | `1` | **open_once** keeps the way out clear. |
| `message` | `87` | Give a hint on contact before opening. |
| `soundtype` | `2` | Use the stone sliding sound set. |

Why west? Imagine standing on the arrow and facing along it. The first move is to **your right**. Face west and your right is north, away from the player. After moving the first 24 units the panel occupies `y = 24…40`, clear of the partition ending at `y = 16`. It can now slide behind the left jamb. Leave the space from `x = -152` to `48` clear for the slide.

Make the far box a [func_illusionary](/reference/func_illusionary/) with no flags. It's opaque but has no collision. It needs neither a signal nor a space to slide into.

## Announce the discovery, not the attack

Quake's `trigger_secret` is [commented out in Hexen II](https://github.com/hexenwail/hexenwail/blob/2dbe8ccfba5e2de42854647cd456c5b756392950/gamecode/hc/h2/triggers.hc#L461-L494). Use a [trigger_once](/reference/trigger_once/) for the announcement. This gives the player feedback, **not** a secret tally.

The supplied map already has one trigger. To recreate it, replace that brush with a `floor` brush from `-160 208 0` to `160 224 160` and turn it into a `trigger_once`. Set `message` to `400` and `soundtype` to `1` for the secret sound. Leave `target` and `angle` unset. The two message numbers in this map are line numbers in the game's [strings.txt](https://github.com/hexenwail/hexenwail/blob/2dbe8ccfba5e2de42854647cd456c5b756392950/gamecode/res/h2/strings.txt#L400), not text to type out.

The trigger fills the room from side to side, **48 units beyond** the false wall. The player has to enter to trip it, but can't skirt it on the way to the [torch](/reference/art_torch/) at `0 304 42` (`spawnflags` = `1`, **FLOATING**). Putting the announcement on the door instead would reward someone who never found the second passage.

For a harder version, remove only `message` from the door. Rebuild, replace the BSP and reload. Touch should now give nothing away; the rotated bricks are the clue. Keep the trigger's message so the player still gets confirmation inside.
