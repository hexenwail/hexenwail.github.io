---
title: "Cheats"
description: "Hexenwail console commands for health, god mode, monster targeting and walking through walls."
weight: 90
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.6 on Linux with retail Hexen II 1.11 (single-player, skills 1 and 3); multiplayer limits checked in the server source"
---

**Save in a separate slot before turning cheats on.** In a running single-player
game, press `~`, type a command and press Enter. Press `~` again to play.

To check where you are without restarting, enter these commands **on their own**:

- `skill` prints the difficulty, for example `"skill" is "1"`. The four cheats
  below work on 0, 1 and 2. On 3 (the hardest), nothing changes and there's no
  error message.
- `map` prints a usage hint, then the level title and short name, for example
  `Current level: Blackmarsh [ demo1 ]`. **Adding a map name starts a new game.**

| Command | Effect | What to look for |
| --- | --- | --- |
| `give h 100` | Sets health **to** 100, not up by 100. | Check the health display. `give h 120` followed by `give h 100` costs you 20 health. |
| `god` | Protects you from ordinary damage. | `godmode ON` or `godmode OFF` |
| `notarget` | Stops monsters from picking you as a new target. It won't stop a projectile already in flight. | `notarget ON` or `notarget OFF` |
| `noclip` | Lets you fly through walls. | `noclip ON` or `noclip OFF` |

The last three commands are switches. Typing one again **changes** its state;
the message tells you the new state. To get clear of a wall, turn on `noclip`,
move into open space just above a floor, then enter `noclip` again and look for
`noclip OFF`. Bypassing a door can skip a puzzle trigger. If the puzzle stops
working, load your earlier save and take the normal route.

**Loading a save restores health and all three switches as they were when you
saved.** If you saved with `noclip` on, you'll still be flying after you load.
Turn it off before saving again, or load the slot from before you used cheats.

**Looking for mana?** `give m 100` does nothing in this engine. Neither
do Quake ammo commands like `give s 50`.

## Visiting a level

Find the short name in the [shipped map list](/raven-maps/) and leave
off `.bsp`. For example, `map demo2` starts a fresh game in Barbican
with all three switches off. You lose unsaved progress and don't bring
your Blackmarsh inventory. To carry puzzle items between maps, use the
exits in the [walkthrough](/play/walkthroughs/).

## Multiplayer limits

Hexen II deathmatch blocks all four commands. Co-op blocks `god` and `noclip`;
`notarget` and `give h` still depend on the server's difficulty. These are the
rules in Hexenwail's [built-in server](https://github.com/hexenwail/hexenwail/blob/28d2d14a3ac0c32a01ec2594bc5428912ddf4cc7/engine/hexen2/host_cmd.c)
and [dedicated server](https://github.com/hexenwail/hexenwail/blob/28d2d14a3ac0c32a01ec2594bc5428912ddf4cc7/engine/hexen2/server/host_cmd.c),
not HexenWorld rules.
