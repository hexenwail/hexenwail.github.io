---
title: "Fixing a leak"
description: "Reading the pointfile, finding the hole, and the tricks for sealing one you cannot find."
weight: 20
updated: "2026-12-11"
verified: "2026-12-11"
verifiedAgainst: "the Hexen II game code in Hexenwail, TrenchBroom 2026.2 and ericw-tools 2.0.0-alpha11 sources (no test compile)"
authors: ["Editor"]
entities: ["func_illusionary", "info_player_start"]
tags: ["no-coding", "compiling"]
---

`qbsp` says the map *leaked*: some entity can see the void outside the map. The `.bsp` is
still written, but qbsp deletes the portal file on a leaking map, so `vis` has nothing to
work with and the map runs unvised, drawing everything everywhere.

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
Never seal a leak with a giant box around the map. It compiles, it vises, and it will run
at a fraction of the framerate forever.
{{< /note >}}
