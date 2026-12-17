---
title: "The classes"
description: "Choose a Hexen II class by how you like to fight. Compare opening tactics, level-up abilities, weapons, armor and starting stats."
weight: 40
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexen II and Portal of Praevus gamecode in Hexenwail 0.8.1.3"
---

For a first trip through [Blackmarsh](/play/walkthroughs/#blackmarsh-getting-into-the-castle),
try the **Paladin** if you like fighting up close or the **Crusader** if you want
a cheap ranged attack as soon as you find your second weapon. Pick the
**Necromancer** for explosive spells or the **Assassin** for ambushes. With
*Portal of Praevus*, the **Demoness** can shoot from the start.

These are the campaign rules in Hexenwail 0.8.1.3, not HexenWorld.
For community releases, [find maps and mods by class](/maps/#by-class).

## Paladin

Draw one enemy round a corner and meet it with your Gauntlets. You have the
highest health rolls but the lowest mana capacity. When you find the
[Vorpal Sword](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/vorpal.hc#L409-L424),
keep swinging even if you run out of blue mana: the blade still hits, just
less hard. Save green mana for enemies out of reach. The Double Bladed Axe
[throws a blade](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/axe.hc#L147-L181).

At **level 3** you can explore underwater without drowning. From **level 6**,
[Divine Intervention](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/damage.hc#L128-L159)
can save you from a killing blow, but don't count on it.

## Crusader

Use the Warhammer to knock lighter enemies back, then step away between swings.
Once you have the Ice Staff, keep your distance: each ordinary shot costs just
one blue mana. If you're out, a **Tome of Power** lets you
[throw the hammer](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/warhamer.hc#L533-L549)
for free.

Reaching **level 3** and every level after it
[refills health and both kinds of mana](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/stats.hc#L351-L360).
From **level 6**, kills can leave a cross. Pick it up for
[Holy Strength](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/soul.hc#L1-L30):
30 seconds of double damage.

## Necromancer

You have the highest mana capacity, but you start with a short-reach Sickle.
Once you find Magic Missiles, back up and aim at the front of a tight group.
The blast can catch neighbours too. A
[Tome of Power](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/magicmis.hc#L263-L285)
turns one missile for two blue mana into three for ten.

From **level 3**, look for skulls after a kill. Collect these
[soul spheres](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/soul.hc#L63-L90)
quickly: the health and mana they restore dwindle to nothing in 15 seconds.
From **level 6**, Sickle hits have a chance to drain life.

## Assassin

Use the Katar (punch dagger) on isolated enemies. With the Crossbow, let a
target come closer before you shoot so the
[three bolts](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/crossbow.hc#L394-L420)
have less room to spread. Step behind cover between volleys.

Don't rely on stealth right away. At **level 3**, stop attacking and
[stand still in deep shadow](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/specials.hc#L20-L70)
to hide. The wait gets shorter as you level up. From **level 6**, strike
from behind with the Katar for a chance at a critical backstab.

## Demoness — Portal of Praevus only

The expansion requires `portals/pak3.pak`. Your starting weapon, BloodFire,
costs no mana. Strafe just outside melee range rather than firing from across
the room: [the shots weaken in flight](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/bldrain.hc#L111-L146)
and eventually disappear.

From **level 3**, [hold jump as you descend](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/client.hc#L2349-L2363)
to glide. From **level 6**, a hit that leaves you below half health can
[restore blue mana](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/allplay.hc#L138-L173).
At **level 7** it starts restoring green mana too.

## Weapons and mana

You start with slot 1. The same [weapon pickup](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/items.hc#L383-L457)
gives each class a different weapon. Slot 2 comes with 25 blue mana and slot 3
with 25 green. Find **both pieces** to use slot 4; each piece gives 25 of
each colour, up to your limit.

| Class | 1 · Free | 2 · Blue | 3 · Green | 4 · Both |
|---|---|---|---|---|
| Paladin | Gauntlets | Vorpal Sword | Double Bladed Axe | Purifier |
| Crusader | Warhammer | Ice Staff | Meteor Staff | SunStaff |
| Necromancer | Sickle | Magic Missiles | Bone Shard | Raven Staff |
| Assassin | Katar | Crossbow | Grenades | Scarab Staff |
| Demoness | BloodFire | Acid Rune | Firestorm | Tempest Staff |

[Using a Tome of Power](/play/configuration/#use-an-artifact) changes how weapons fire and often raises the mana cost.
With the Tome active, the [Tempest Staff](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/weapons.hc#L492-L503)
needs only two of each colour to start firing instead of six, but holding
fire spends mana on each lightning strike.

## Which armor to pick up {#armor}

Hold **Tab** for the full inventory. The [number beside each piece](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/engine/hexen2/sbar.c#L579-L603)
is durability, not a percentage. **Take any piece you're missing.** You can
wear all four at once. If your helmet still shows **+20**, leave a second
helmet for the return trip. In both [Hexen II](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/items.hc#L759-L789)
and [Portal](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/items.hc#L811-L841),
walking over it uses it up and sets that piece back to 20, not 40.

Don't judge protection by the [status bar total](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/engine/hexen2/sbar.c#L681-L702).
A [fresh breastplate](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/engine/hexen2/sbar.c#L161-L168)
alone shows **6** for a Paladin and **12** for a Necromancer, but it adds
**25%** damage absorption for the Paladin and just **5%** for the Necromancer.
An amulet does the reverse. The [Crusader](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/damage.hc#L16-L40)
gets 25% from a helmet; the [Assassin and Demoness](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/damage.hc#L286-L316)
get 25% from a breastplate. In Hexenwail's [bundled gamecode](/play/troubleshooting/#gamecode),
the [pieces add up](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/damage.hc#L434-L456)
to 55% for a full set. With any armor on, you also get
[0.1 percentage point per level](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/damage.hc#L709-L731).

## Starting stats

The game rolls these stats for a new character. **Max mana** is the limit
for **each** colour, not the amount you start with or a shared pool.

| Class | Health | Max mana | Strength | Intelligence | Wisdom | Dexterity |
|---|---|---|---|---|---|---|
| Paladin | 70–85 | 84–94 | **15–18** | 6–10 | 6–10 | 10–13 |
| Crusader | 65–75 | 88–98 | 12–15 | 10–13 | **15–18** | 6–10 |
| Necromancer | 65–75 | **96–106** | 6–10 | **15–18** | 10–13 | 8–12 |
| Assassin | 65–75 | 92–102 | 10–13 | 6–10 | 12–15 | **15–18** |
| Demoness | 65–75 | 90–100 | 11–14 | 9–13 | 11–14 | 9–13 |

The [base game](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/stats.hc#L61-L177)
and [expansion](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/portals/stats.hc#L74-L198)
use the ranges above, but the rolls favour the high end. The game rounds up
and caps the result, so a Paladin is much more likely to roll 18 Strength
than 15.

[Level gains](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/gamecode/hc/h2/stats.hc#L377-L414)
vary through level 10, then become fixed. The Paladin has the largest health
gains and the Necromancer the largest mana gains. Maximum health stops at 150.
