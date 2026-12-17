---
title: "Hubs and puzzle pieces"
description: "Connecting maps into a hub, and moving puzzle items between them without losing state."
weight: 40
updated: "2026-12-17"
verified: "2026-12-11"
verifiedAgainst: "the Hexen II game code in Hexenwail, TrenchBroom 2026.2 and ericw-tools 2.0.0-alpha11 sources (no test compile)"
authors: ["Editor"]
entities: ["trigger_changelevel", "info_player_start", "puzzle_piece", "puzzle_static_piece", "func_door"]
tags: ["mapping-academy", "hubs"]
---

Hexen II's hub system is its defining structural feature and its least documented one.

## What a hub actually is

A set of maps that share persistent state: doors you opened stay open, items you dropped
stay dropped, and puzzle pieces travel with you across the transition.

The link between two maps is a `trigger_changelevel` with two keys: `map`, the map to go
to, and `target`, the name of the spot to arrive at. In the destination, the player
spawns at the `info_player_start` whose `targetname` equals that `target`, or at the first
`info_player_start` in the map if none does.

```ini
{
"classname" "trigger_changelevel"
"map" "tomb2"
"target" "from_tomb1"
}
```

In single player every such transition saves the state of the map you leave and restores
the one you enter if you have been there before, which is what makes the hub persistent.
The `END_OF_UNIT` and `END_OF_EPISODE` flags still show in the editor, but the code that
read them is commented out.

## Puzzle pieces

Hexen II does not use keys the way Quake does. A piece is a `puzzle_piece` entity whose
`puzzle_id` names it (five characters or fewer) and whose `netname` is what the player
sees on pickup. A door asks for up to four pieces by id, in `puzzle_piece_1` to
`puzzle_piece_4`. `no_puzzle_msg` is what a player without them is told; like `message`,
it is a line number in `strings.txt`, not the text itself.

Use a real model name: the Bones of Loric in `demo1` use `keep1`, which
selects `models/puzzle/keep1.mdl`. Place the pickup away from the door,
then give the door brush the matching property:

```ini
{
"classname" "puzzle_piece"
"puzzle_id" "keep1"
"netname" "Bones of Loric"
"origin" "0 0 32"
}
{
"classname" "func_door"
"puzzle_piece_1" "keep1"
}
```

Want the bones to appear on an altar after the player opens the door?
Give the door a `target` and a `puzzle_static_piece` on the altar the matching
`targetname`. Set its `puzzle_id` to `keep1`. This displays the model without
offering a second pickup.

Two door spawnflags change what happens to the pieces: `remove_pp` takes them from the
player when the door opens, and `no_pp` inverts the test, so the door opens only for a
player who does not carry them all.

## Common failures

- **The door ignores the piece.** `puzzle_piece_1` must equal the piece's `puzzle_id`
  exactly.
- **The player arrives at the wrong place.** The trigger's `target` matches no
  `targetname` on an `info_player_start` in the destination, so the first one wins. Give
  every arrival point its own name.
- **State resets while testing.** Starting a map with `map` from the console begins a new
  game; travel between hub maps through their triggers to see saved state.
