---
title: "Entity reference"
description: "Look up keys, spawnflags and examples, or find a tutorial that uses an entity."
---

Browse by [category](#by-category), [name](#alphabetical),
[editable map](#source-maps) or [tutorial](#cross-index). [Look up a shipped map](/raven-maps/)
to see which entities it uses. The reference covers the Hexen II editor
declarations and selected additions from Portal of Praevus. A declaration
isn't a guarantee that an entity works: look for notes about disabled
code and flags that the game ignores. Counts are for documented classes only.

## Why an entity doesn't spawn {#spawn-filters}

Check `spawnflags` before moving the entity. The engine can remove it
before its own code runs. Add each **value** once, not the bit numbers.
For example, `4098` on a [rotating door](/reference/func_door_rotating/#spawnflags)
means **4096** (absent on Easy) plus **2** (reverse the swing).
Change it to `2` to keep the swing and put the door back on Easy.
Leave the separate `flags` key alone.

| Skip this entity for | Values to add |
| --- | --- |
| Single-player classes | Paladin **256**, Crusader **512**, Necromancer and Demoness **1024**, Assassin **2048** |
| Difficulty | Skill 0 **4096**, skill 1 **8192**, skills 2 and 3 **16384** |
| Game mode | Deathmatch **32768**, co-op **65536**, single player **131072** |

Class filters apply only in single player. Difficulty filters also apply
in multiplayer. The Demoness shares the Necromancer bit: **262144** won't
exclude her. See the [Hexenwail 0.8.1.6 spawn checks](https://github.com/hexenwail/hexenwail/blob/0.8.1.6/engine/h2shared/pr_edict.c#L3006-L3083).
