---
title: "Cheats"
description: "Hexenwail console commands for health, god mode, monster targeting and walking through walls."
weight: 90
updated: "2026-12-17"
---

Save in a separate slot first. In a running **single-player** game, press `~`,
type one command, press Enter and close the console with `~`. These commands
work on the first three difficulties (`skill` 0, 1 or 2). On the hardest one
the engine ignores them without an error.

| Command | Effect | How to undo it |
| --- | --- | --- |
| `give h 100` | Sets health **to** 100. If you had 120, you lose 20. | Reload your save to restore the old value. |
| `god` | Protects you from ordinary damage. | Type `god` again and look for `godmode OFF`. |
| `notarget` | Stops monsters from picking you as a new target. It doesn't stop a projectile already in flight. | Type `notarget` again. |
| `noclip` | Lets you fly through solid walls. | Move into open space just above a floor, then type `noclip` again. |

For example, to scout a room behind a locked door, turn on `notarget`, then
`noclip`. Look around and return through the same door before turning both off.
Flying through a doorway can skip the trigger that starts a lift or advances a
puzzle. If something no longer works, reload and walk the route normally.

**No response?** Check the difficulty with `skill`. All four commands are blocked
in deathmatch. In co-op the Hexen II server also blocks `god` and `noclip`, but
not `notarget` or `give h`. These are Hexenwail's Hexen II rules, not a guide to
HexenWorld servers. Old Quake ammo recipes such as `give s 50` do nothing here.

## Visiting a level

`map` alone prints the current level and its short name. **Adding a name starts
a new game on that map** and discards unsaved progress. For instance, `map demo2`
starts Barbican without your trip through Blackmarsh. Use it to practise the
[catapult jump](/play/secrets/), not to carry a puzzle item between maps.
For that, use the exits in the [walkthroughs](/play/walkthroughs/).

Source: Hexenwail's [console command handlers](https://github.com/hexenwail/hexenwail/blob/4d6ea76edc7e4b3eca6fb51846bc1d73ad7e1354/engine/hexen2/host_cmd.c).
