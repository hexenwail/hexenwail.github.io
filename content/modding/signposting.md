---
title: "Signposting: a wall clue and a lasting objective"
description: "Make a readable sign, then give Portal of Praevus players a task they can look up after leaving the room."
weight: 90
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1 engine and HexenC sources; indices checked against retail Hexen II and Portal of Praevus text tables and BSPs (no test compile or playthrough)"
authors: ["Editor"]
entities: ["plaque", "trigger_activate", "trigger_once", "trigger_objective"]
tags: ["no-coding", "brush-entities"]
---

A wall clue is easy to miss. Put a `plaque` where the player can stop to read it.
In **Portal of Praevus** you can also record a task as they enter the room, even
if they walk straight past the sign. These are separate events.

## Put a sign on the north wall

Start with a copy of the [starter room](/modding/getting-set-up/) named
`signs.map`. Keep the wall intact. Draw a box from `-32 120 24` to `32 128 80`
and texture it with `floor` so it stands out against the brick. Turn just that
box into a `plaque` and set `message` to `106`.

Rebuild and copy `signs.bsp` as in the starter guide. Launch Hexen II with
`-noportals +map signs`. Walk straight ahead into the sign while looking at it.
You should see a short label. Back away and it should disappear. No Use key is
needed. The sign also works in Portal of Praevus. HexenWorld defines `plaque`
too, but **deathmatch disables reading** in all three games.

Want the player to visit the west wall first? Set the sign's `targetname` to
`read_me` and its `spawnflags` to `2` (deactivated). Draw a second brush from
`-128 -32 0` to `-96 32 96`. Make it a `trigger_activate` with `target` set to
`read_me` and `spawnflags` set to `1` (ONCE). Rebuild. Try the sign before
and after touching the west wall. The trigger unlocks it, notifies nobody and
cannot toggle it back off.

## Keep a task on the list (Portal of Praevus only)

1. Draw a `trigger_once` brush across the north approach, from `-112 48 0` to
   `112 64 96`. Set `target` to `show_task`.
2. Place a `trigger_objective` **point** at `0 80 48`. Set `targetname` to
   `show_task`, `frags` to `22` and `spawnflags` to `1` (force on).
3. Duplicate the pair. Move the brush to the south approach, from `-112 -64 0`
   to `112 -48 96`, and the point to `0 -80 48`. Change the new pair's `target`
   and `targetname` to `clear_task`. Keep `frags` at `22` but set the new
   point's `spawnflags` to `2` (force off).

Rebuild, copy the BSP and launch with `-portals +map signs`. Hold **Objectives**
(`+infoplaque`) at the start, after walking north and after walking back past
the start to the south wall. The entry should be absent, present, then absent.
Crossing north again won't restore it: each point is used up. Reload with
`map signs` for a fresh run.

## Pick the right line

The sample numbers exercise the two displays; they don't tell a single story.
For your map, open the active game's text files with line numbers on. Count
blank lines too. A sign uses `strings.txt` line **106** as `message 106`.
An objective uses `infolist.txt` line **23** as `frags 22` because the first
objective is **0**. Neither key accepts the words themselves.
