---
title: "Signposting: a wall clue and a lasting objective"
description: "Make a readable sign, then give Portal of Praevus players a task they can look up after leaving the room."
weight: 90
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1 on Linux, retail Hexen II and Portal of Praevus, ericw-tools 2.0.0-alpha11"
authors: ["Editor"]
entities: ["plaque", "trigger_activate", "trigger_once", "trigger_objective", "info_player_start", "light"]
tags: ["no-coding", "brush-entities"]
---

A wall clue is easy to miss. Put a `plaque` where the player can stop to read it.
In **Portal of Praevus** you can also record a task as they enter the room, even
if they walk straight past the sign. These are separate events.

## Try the finished rooms

Save the source you want beside [room.wad](/modding/getting-set-up/room.wad).
Each room uses the same player start and light so you can compare the events.

- [signs.map](/modding/signposting/signs.map) — read a sign. Put `signs.bsp`
  in `data1/maps/` and launch with `-noportals +map signs`.
- [gated.map](/modding/signposting/gated.map) — unlock the sign first. Put
  `gated.bsp` in `data1/maps/` and launch with `-noportals +map gated`.
- [tasks.map](/modding/signposting/tasks.map) — add and clear a mission-pack
  objective. Put `tasks.bsp` in `portals/maps/` and launch with
  `-portals +playerclass 1 +map tasks`.

Compile in the folder with the source and WAD. Replace `signs` in all three
commands with `gated` or `tasks` for the other rooms.

```sh
qbsp -hexen2 signs.map
vis signs.bsp
light -extra4 signs.bsp
```

The starting view faces north. If the mission pack opens its main menu over
the room, press **Esc** to play.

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

Want the player to visit the west wall first? Save a copy as `gated.map`.
Set the sign's `targetname` to
`read_me` and its `spawnflags` to `2` (deactivated). Draw a second brush from
`-128 -32 0` to `-96 32 96`. Make it a `trigger_activate` with `target` set to
`read_me` and `spawnflags` set to `1` (ONCE). Rebuild and run `gated`. Walk
up to the sign, back up to the start, then strafe left to the west wall.
Return to the middle and approach the sign again. The trigger unlocks it and
cannot toggle it back off.

## Keep a task on the list (Portal of Praevus only)

Save a copy of the original `signs.map` as `tasks.map`. Leave the sign active.

1. Draw a `trigger_once` brush across the north approach, from `-112 48 0` to
   `112 64 96`. Set `target` to `show_task`.
2. Place a `trigger_objective` **point** at `0 80 48`. Set `targetname` to
   `show_task`, `frags` to `22` and `spawnflags` to `1` (force on).
3. Duplicate the pair. Move the brush to the south approach, from `-112 -64 0`
   to `112 -48 96`, and the point to `0 -80 48`. Change the new pair's `target`
   and `targetname` to `clear_task`. Keep `frags` at `22` but set the new
   point's `spawnflags` to `2` (force off).

Compile `tasks.map`, copy `tasks.bsp` into `portals/maps/` and launch with
`-portals +playerclass 1 +map tasks`. Select the Paladin before loading the
map so a fresh install doesn't stop at “You must choose a playerclass!”.
Hold **Objectives** (default **O**) in the game, not
in the console. If the key is unbound, enter `bind o +infoplaque` in the
console, close it and hold **O**.

Check at the start, after walking north, then after backing past the start to
the south wall. Expect an empty list, one task, then an empty list. Crossing
north again won't restore it: each point is used up. Reload with `map tasks`
for a fresh run.

## Pick the right line

The sample numbers exercise the two displays; they don't tell a single story.
For your map, open the active game's text files with line numbers on. Count
blank lines too. A sign uses `strings.txt` line **106** as `message 106`.
An objective uses `infolist.txt` line **23** as `frags 22` because the first
objective is **0**. Neither key accepts the words themselves.
