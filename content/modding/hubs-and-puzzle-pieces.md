---
title: "Hubs and puzzle pieces"
description: "Build two connected maps. Unlock a door with the Bones of Loric, then replace the lock with a floor switch in the other room."
weight: 40
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "ericw-tools 2.0.0-alpha11 and Hexenwail 0.8.1.6 (0.8.1.8 for the cross-map switch) on Linux with retail Hexen II"
authors: ["Editor"]
entities: ["trigger_changelevel", "info_player_start", "puzzle_piece", "puzzle_static_piece", "func_door", "trigger_crosslevel", "trigger_crosslevel_target"]
tags: ["mapping-academy", "hubs"]
---

## Build both rooms

Save [hubgate.map](/modding/hubs-and-puzzle-pieces/hubgate.map),
[hubbones.map](/modding/hubs-and-puzzle-pieces/hubbones.map) and
[room.wad](/modding/getting-set-up/room.wad) in one working folder. You can
edit and reuse both maps. With [ericw-tools on your path](/modding/getting-set-up/#compiling),
run these commands there:

```sh
qbsp -hexen2 hubgate.map
vis hubgate.bsp
light -extra4 hubgate.bsp
qbsp -hexen2 hubbones.map
vis hubbones.bsp
light -extra4 hubbones.bsp
```

Copy **both** BSPs to `data1/maps/`. Start a single-player game with
`-noportals +map hubgate`. You can also enter `map hubgate` in the console
while playing the base game. Save any game in progress first.

1. Walk straight into the closed door. It should ask for the Bones of Loric.
2. Walk backwards through the arch behind you. This takes you to `hubbones`.
3. Walk straight ahead over the low step to pick up the bones. Continue
   through the far arch. You arrive back in `hubgate`, facing the door.
4. Touch the door again. It rises, revealing the bones on an altar.
5. Make the same round trip. The step should now be empty and the door
   should still be open.

## Linking maps {#what-a-hub-actually-is}

Open the maps in TrenchBroom. Each exit is a **brush** tied to
[`trigger_changelevel`](/reference/trigger_changelevel/). Its `map` is the
destination BSP name without the extension. Its `target` matches the
`targetname` of an [`info_player_start`](/reference/info_player_start/)
in the **other** map.

- **Outward:** in `hubgate`, set `map` to `hubbones` and `target` to
  `from_gate`. In `hubbones`, name the start at `0 -144 32` `from_gate`.
- **Return:** in `hubbones`, set `map` to `hubgate` and `target` to
  `from_bones`. In `hubgate`, name the start at `0 -112 32` `from_bones`.

The return start is 112 units behind the unnamed start at `0 0 32`,
but clear of the exit brush. A start touching an exit can send the
player straight back. Keep the entrance name unique: `target` can
also fire matching entities in the map you're leaving.

In single player the game saves the map you leave and restores it on
your next visit. A door that normally closes after a few seconds still
closes. This one stays up because it's a [puzzle door](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/hc/h2/doors.hc#L988-L992).
The editor's `END_OF_UNIT` and `END_OF_EPISODE` flags
[don't clear the hub](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/gamecode/hc/h2/client.hc#L349-L369).

## Puzzle pieces

Follow `keep1` through the two maps. Three different entities use it:

- **Pickup:** the [`puzzle_piece`](/reference/puzzle_piece/) in `hubbones`
  uses `puzzle_id` = `keep1` to load `models/puzzle/keep1.mdl`. `netname`
  is the name printed on pickup. Changing that text won't change the lock.
- **Lock:** the [`func_door`](/reference/func_door/) in `hubgate` requires
  `puzzle_piece_1` = `keep1`. Its `no_puzzle_msg` is `21`, the line number
  in the base game's `Strings.txt`, not the message itself. `angle` = `-1`
  makes the door rise. `remove_pp` (64) takes the piece when the door opens.
- **Display:** the door's `target` is `altar`. A
  [`puzzle_static_piece`](/reference/puzzle_static_piece/) with that
  `targetname` shows the `keep1` model above the plinth. It's not another
  pickup. Set its height yourself; it won't drop to the floor.

## Require two pieces {#two-pieces}

Add a Treasury Key off the straight path so you can try the door with
just the bones. In TrenchBroom, edit the same two maps:

1. In `hubbones.map`, duplicate the `puzzle_piece` at `0 0 40`. Set the
   **copy's** `origin` to `96 0 40`, `puzzle_id` to `trkey` and `netname`
   to `Treasury Key`. It drops to the floor between the right-hand pillars.
2. In `hubgate.map`, select the `func_door`. Keep `puzzle_piece_1` = `keep1`
   and add `puzzle_piece_2` = `trkey`. Keep `spawnflags` = `64` (`remove_pp`
   on, `no_pp` off). The door checks up to four IDs; `no_pp` (128)
   reverses the test. Change `no_puzzle_msg` from `21` to `27` so the
   same hint works whichever piece is missing.
3. Save, rebuild and copy **both** BSPs as above. Start fresh with `map hubgate`.

Walk backwards through the arch, then straight over the step and out
the far arch. With only the bones, touching the door gives **“The door
is barred”**. It stays shut and you keep the bones. The key alone gives
the same result.

Go back to `hubbones`. From the empty step, strafe right to collect the
key, then return to the middle and continue through the arch. Touch the
door with both pieces. It rises and takes both; only the bones appear
on the altar. To check in single player, enter `edict 1` in the console:
`puzzle_inv1` and `puzzle_inv2` held `keep1` and `trkey` before the touch
and are now empty.

Make one more round trip. Both pickup spots stay empty, the door stays
open and the altar still shows the bones.

## Open a gate from another map {#cross-map-switch}

Replace the puzzle lock with a floor switch in `hubbones`. Keep the
bones so you can prove that carrying them no longer opens the door.
Work on copies of the **original** downloads, not the two-piece version.
Keep the same filenames and back up both installed BSPs.

1. In `hubbones.map`, make a low pad between the right-hand pillars.
   Draw a world brush with opposite corners `72 -32 0` and `120 32 8`.
   Use the `ceil` texture so it stands out from the floor.
2. Directly above it, draw a separate `floor` brush from `72 -32 8` to
   `120 32 72`. Tie **only this brush** to
   [`trigger_crosslevel`](/reference/trigger_crosslevel/). Set `spawnflags`
   to `4` (`trigger3` alone). Leave `target` and `map` blank.
3. In `hubgate.map`, select the `func_door`. Remove `puzzle_piece_1` and
   `no_puzzle_msg`. Change `spawnflags` from `64` to `32` (`NORMAL_MOVE`).
   Add `targetname` = `switch_gate` and `wait` = `-1` so it stays up.
   Keep `angle` = `-1` and `target` = `altar`.
4. In the same room, draw a `floor` brush from `-120 0 96` to `-104 16 112`.
   Tie it to [`trigger_crosslevel_target`](/reference/trigger_crosslevel_target/).
   Set `spawnflags` = `4` and `target` = `switch_gate`. Nobody needs to
   touch this brush. It checks the saved switch on entry, including on
   a return visit, then fires the door locally if the switch is set.
5. Rebuild and copy both BSPs as above. Start with `map hubgate`.

**Miss the pad.** Back through the arch, collect the bones and go straight
through the far arch. Give the door five seconds, then walk into it.
It stays shut.

**Step on the pad.** Back through the arch again. From the empty step,
strafe right onto the pad, then left to the middle. Walk through the far
arch. Watch the door for a few seconds: it rises without a touch, revealing
the bones on the altar. Make another straight trip without the pad. The
gate stays open.

The **flag** links the maps, not `switch_gate`. Reserve one of the hub's
eight switches for this job. Setting the receiver to `3` listens for
switch **1 or 2**, not switch **3** (`4`), so the gate stays shut even
after you step on the pad.

Use `map hubgate` to clear the switch and start over, not to travel between
rooms. To restore the puzzle lock, put both original BSPs back and start
fresh.

## Common failures

- **The door ignores the piece.** `puzzle_piece_1` must equal the piece's `puzzle_id`
  exactly.
- **The player arrives at the wrong place.** The trigger's `target` matches no
  `targetname` on an `info_player_start` in the destination, so the first one wins. Give
  every arrival point its own name.
- **State resets while testing.** Starting a map with `map` from the console begins a new
  game; travel between hub maps through their triggers to see saved state.
