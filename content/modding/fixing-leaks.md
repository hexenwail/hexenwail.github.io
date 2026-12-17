---
title: "Finding BSP leaks"
description: "Use the pointfile to trace a leak from an entity to a gap in the world brushes."
weight: 20
updated: "2026-12-17"
verified: "2026-12-11"
verifiedAgainst: "the Hexen II game code in Hexenwail, TrenchBroom 2026.2 and ericw-tools 2.0.0-alpha11 sources (no test compile)"
authors: ["Editor"]
entities: ["func_illusionary", "func_wall", "info_player_start"]
tags: ["no-coding", "compiling"]
---

A leak is a path from an entity to the void outside the map. `qbsp` still writes
the `.bsp` but deletes the portal file, so `vis` cannot calculate visibility.

## Read the pointfile

qbsp writes a `.pts` file next to the map: a line from an entity, through the hole, to the
void. Put it in `maps/` beside the `.bsp`, load the map, and type in the console:

```
pointfile
```

Hexenwail draws it as arrows rather than a dotted line, so the direction of travel is
obvious. Follow it to where it leaves the map.

## The usual holes

1. A brush that looks flush but is off by a fractional unit.
2. An entity outside the map — the leak line starts *at* it, so that is your clue.
3. A brush entity used as a wall, such as `func_illusionary` or a door. Only world brushes
   seal the map; entities never do.

{{< note >}}
An outer box hides the leak but leaves the space outside the level in the
visibility calculations. Seal the gap itself.
{{< /note >}}

## If the line goes through a wall

Hide brush entities in the editor. If the missing wall was the only thing between
the room and the void, make it a solid world brush. For a window or a secret passage,
build the space on the far side and seal its outer walls, floor and ceiling with
world brushes instead. Run `qbsp` again before putting the detail back.

Now fit a thin brush across the opening:

- **Window:** Make it a `func_wall` and check `TRANSLUCENT`. You can see the space
  beyond the pane but cannot walk through it.
- **Secret passage:** Make it a `func_illusionary`, leave `TRANSLUCENT` off and
  align the texture with the surrounding wall. You can walk through what looks
  like solid stone.

If the passage still blocks you, check for a world brush left across the opening.
Changing transparency won't change collision, and neither entity seals a leak.
