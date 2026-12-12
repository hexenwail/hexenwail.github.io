---
title: "The classes"
description: "Paladin, Crusader, Necromancer, Assassin — and the Demoness in Portal of Praevus."
weight: 40
updated: "2026-12-11"
verified: "2026-12-11"
---

hexenworld.com had a Classes page and it is one of the few pieces of that site that is
still searched for. Here it is again, rewritten, with the numbers read out of the game code
itself (`stats.hc` and `weapons.hc` in the HexenC source).

## Starting stats

You do not start with fixed stats. When you create a character the game rolls each one
inside a range that belongs to your class, so two Paladins can begin with different health.
These are the ranges as the game code writes them:

| Class | Health | Mana | Strength | Intelligence | Wisdom | Dexterity |
|---|---|---|---|---|---|---|
| Paladin | 70–85 | 84–94 | **15–18** | 6–10 | 6–10 | 10–13 |
| Crusader | 65–75 | 88–98 | 12–15 | 10–13 | **15–18** | 6–10 |
| Necromancer | 65–75 | **96–106** | 6–10 | **15–18** | 10–13 | 8–12 |
| Assassin | 65–75 | 92–102 | 10–13 | 6–10 | 12–15 | **15–18** |
| Demoness | 65–75 | 90–100 | 11–14 | 9–13 | 11–14 | 9–13 |

The bottom number of each range never comes up. The roll (`stats_compute`) scales a random
number across one more than the range, caps it at the top and rounds up, so it lands on the
lowest value only if the random number is exactly zero. The top value is the most likely
roll, twice as likely as each value between: a Paladin's Strength is 16, 17 or 18, and 18
half the time.

Each class has one stat at the top of the scale, shown in bold. The Paladin alone starts
with more health. The Demoness has no peak and no weak spot: every stat sits in the middle.

Levelling up adds health and maximum mana each time, more of both up to level 10 and a fixed
amount per level after that. The Paladin gains the most health per level and the least mana;
the Necromancer gains the most mana.

## Weapons and mana

Every class carries four weapons, in the same four slots, and pays for them the same way:

| Slot | Costs |
|---|---|
| 1 | nothing: always usable |
| 2 | blue mana |
| 3 | green mana |
| 4 | blue **and** green mana |

Under a **Tome of Power** each weapon fires its powered-up shot, with its own mana
requirement: usually higher, but not always (the Demoness's Tempest Staff needs less mana
to fire when tomed).

## Paladin

The highest Strength, the most health to start with, and the most gained per level.

1. Gauntlets
2. Vorpal Sword
3. Axe
4. Purifier

## Crusader

The highest Wisdom.

1. Warhammer
2. Ice Mace
3. Meteor Staff
4. Sunstaff

## Necromancer

The most mana, the highest Intelligence and the lowest Strength.

1. Sickle
2. Magic Missile
3. Bone Shards
4. Raven Staff

## Assassin

The highest Dexterity.

1. Punch Dagger
2. Crossbow
3. Grenades
4. Scarab Staff

## Demoness — Portal of Praevus only

The fifth class arrives with the mission pack and needs `portals/pak3.pak`. Her stats are
the most even of all five (see the table above).

1. Blood Rain
2. Acid Rune
3. Fire Storm
4. Tempest Staff
