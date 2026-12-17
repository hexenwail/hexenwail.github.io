---
title: "Finding BSP leaks"
description: "Trace a leak through a wall that looks solid, repair it in TrenchBroom and check the result with qbsp and vis."
weight: 20
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "TrenchBroom 2026.2, ericw-tools 2.0.0-alpha11 and Hexenwail 0.8.1.3 with retail Hexen II on x86-64 Linux"
authors: ["Editor"]
entities: ["func_illusionary", "func_wall", "info_player_start"]
tags: ["no-coding", "compiling"]
---

A leak is a path from an entity to the void outside the map. If `qbsp`
reports **Leak file written**, stop before running `vis`. You may still
have a playable BSP, but you don't have the portal file `vis` needs.

## Reproduce a leak

Save [leak.map](/modding/fixing-leaks/leak.map) and
[room.wad](/modding/getting-set-up/room.wad) together in a fresh folder.
This is the [starter room](/modding/getting-set-up/) with one change:
the north wall is a [`func_wall`](/reference/func_wall/). It stops the player, but it doesn't
seal the room. In that folder, run:

```sh
qbsp -hexen2 leak.map
```

Look for these lines in the output:

```text
WARNING: Reached occupant "info_player_start" at (0 0 32), no filling performed.
Leak file written to leak.pts
```

The warning gives you **one end of the path**, not the location of the
hole. Leave the [player start](/reference/info_player_start/) where it is.

## Read the pointfile

Open `leak.map` in TrenchBroom. Choose **File → Load Point File…** and
select `leak.pts`, not `leak.leak.prt`. Follow the green line with
**View → Camera → Move Camera to Next Point** (`.`). Use `,` to go back.

In this room the first segment runs from `0 0 32` to `0 156 0`. The
north wall spans `y = 128` to `144`, so the line passes through it near
the floor. Select the wall. The status bar should say **1 brush
(func_wall)**.

### Inspect it in Hexenwail

To see the same path in game, copy **both** `leak.bsp` and `leak.pts`
to `data1/maps/`. Start Hexen II, open the console and enter `map leak`.
Back up a few steps. The **Leak** label marks the start of the line,
not the broken wall. The red arrows are easier to see from one side.

- Enter `r_pointfile_depthtest 0` to see the rest of the path through
  walls and floors. Restore `r_pointfile_depthtest 1` afterwards.
- If you copied the `.pts` after loading the map, enter `pointfile`.
  This reloads the arrows without the label. `couldn't open maps/leak.pts`
  means the engine couldn't find that file.

Hexenwail [looks for a pointfile automatically](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/engine/hexen2/gl_rmisc.c#L591-L604)
when a BSP has no visibility data. Skipping `vis` can also produce that
warning, even in a sealed room.

## Repair the room

Right-click the selected north wall in TrenchBroom and choose **Make
Structural**. This moves the brush back into the world. Save `leak.map`
and run:

```sh
qbsp -hexen2 leak.map
vis leak.bsp
light -extra4 leak.bsp
```

After `qbsp`, check for a fresh **`leak.prt`** and no leak warning
before continuing. The similarly named `leak.leak.prt` is a diagnostic
file that can survive the repair. It isn't the input to `vis`.

Replace the BSP in `data1/maps/`, remove the old `leak.pts` **there**
and run `map leak` again. You should see the lit room without arrows.
If you keep the old copy, `pointfile` will still draw yesterday's path
on the repaired map.

## The usual holes

1. A brush that looks flush but is off by a fractional unit.
2. An entity accidentally left outside. Check the coordinates in the
   warning before rebuilding any walls.
3. A door, `func_wall` or `func_illusionary` where the outer wall should be.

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

- **Window:** Make it a [`func_wall`](/reference/func_wall/) and check `TRANSLUCENT`. You can see the space
  beyond the pane but cannot walk through it.
- **Secret passage:** Make it a [`func_illusionary`](/reference/func_illusionary/), leave `TRANSLUCENT` off and
  align the texture with the surrounding wall. You can walk through what looks
  like solid stone.

If the passage still blocks you, check for a world brush left across the opening.
Changing transparency won't change collision, and neither entity seals a leak.
