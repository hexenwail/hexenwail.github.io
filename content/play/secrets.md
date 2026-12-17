---
title: "Blackmarsh secrets"
description: "Open the rider mural, find both Chaos Devices and pick up the Mystic Urn in the first three Hexen II levels. Includes the easy Mill Key route."
weight: 80
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.3, retail single-player pickup checks using setpos on Linux, and matching November 1997 demo map entities"
---

**Why does the counter say 0/0?** Hexen II left Quake’s
[secret counter trigger disabled](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/triggers.hc#L461-L494).
You can uncover a passage without changing that number. Look for the
pickup message or the moving wall instead.

These detours work in the three opening maps. For the route between them,
use the [castle walkthrough](/play/walkthroughs/#blackmarsh-getting-into-the-castle).
Type `skill` in the console to check your difficulty without changing it.

## Blackmarsh: the two riders {#rider-mural}

From the praying angel at the start, climb either ramp into the room with
two stone horsemen. Look at the rider on your **right** as you enter.

1. Hit the round rune sticking out of the **bottom right** corner. It looks
   like an upside-down Y with a stem between the branches. You can reach it
   with your starting weapon.
2. Turn around. The **opposite** rider slides aside. Get past the flame,
   watch for spiders and drop down. Stop before the white teleporter. On
   the easiest setting (`skill 0`) there's a **Tome of Power** here. On
   higher settings the empty step is normal.
3. Face the bars. Walk into the button with three triangles on your left.
   Look for **You hear a door across the room open**. The bars in front of
   you stay shut. You've opened the way from the underwater teleporter to
   Loric's wheel room for later.
4. Take the white teleporter back to the riders.

## Barbican: the catapult ledge {#glyph}

Save before you launch. From the cave mouth, face the battlements and
press Fire on the catapult. Tap Back in the air to land **on** the wall
rather than sailing over it. The **Glyph of the Ancients** is just right
of the launch line, tucked against the raised stonework.

Brake earlier if you overshoot, later if you hit the front of the wall.
The [catapult varies the throw](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/cat2.hc#L97-L114),
so the same timing won't always land you in the same place.

## Barbican: the two Mill Key locations {#mill-key}

The key moves with the [difficulty setting](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/engine/h2shared/pr_edict.c#L2943-L2948).
There is only **one** to collect.

- **Easiest:** swim left from the raised drawbridge into the side moat.
  Climb the grassy bank by the Old Tower and look past the barrels for a
  tree and a body. The key is on the grass between them. You don't need
  to break the tower seal for it.
- **Other difficulties:** break the seal with the ballista and enter the
  tower teleporter. On arrival, walk forward for a **Tome of Power** and
  the **Mill Key**. Don't jump off the ledge yet.

**First Chaos Device:** turn around where you picked up the Tome and walk
back past your landing spot. The device is at the other end of the ledge.
Using one sends you to a player start, not back to this ledge.

## Barbican: under the market {#market-well}

**Second Chaos Device:** take a breath at the market well and swim straight
down. At the bottom there's only one way out along the floor. Follow the
brick tunnel to the device at the bend. Turn around and swim back up the
well for air. The passage around the corner is a longer swim toward the moat.

**Ring of Water Breathing:** on the next trip to Barbican, face the
Mithril Wall from the water outside the Castle Key recess. Turn right and
follow the moat to the bend. Look **above the bottom**: the ring floats
in the water and you can swim under it. Take the right turn through the
iron door to get back to the central moat.

## The Mill: the barrel ledge {#mystic-urn}

At the mill building, follow the ramp on the right. Keep climbing past
the wooden door that takes the Mill Key. On the highest wooden ledge,
look between the barrels for a **Mystic Urn** marked with a gold symbol.
Walk up to it rather than attacking the planks underneath. The platform
can break and drop the barrels.

Save the urn for a fight: it adds 100 health at normal health levels,
but the extra health above your maximum drains away.

For another route into the fort, see [Alex Fung's Blackmarsh guide](https://alexfung.info/favorite/game/hexen21.htm).
