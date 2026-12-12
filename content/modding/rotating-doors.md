---
title: "Rotating doors"
description: "Swinging doors that hinge where you want them to, not where the world origin is."
weight: 30
updated: "2026-12-11"
verified: "2026-12-11"
verifiedAgainst: "the Hexen II game code in Hexenwail, TrenchBroom 2026.2 and ericw-tools 2.0.0-alpha11 sources (no test compile)"
authors: ["Editor"]
entities: ["func_door_rotating", "func_door", "func_rotating"]
tags: ["no-coding", "brush-entities"]
---

A `func_door_rotating` swings about an **origin brush**. Omit the origin brush and it
hinges on the world origin, which sends your chapel doors across the map at the default
speed of 100 degrees per second.

## The origin brush

Make a small brush, texture it entirely with `origin`, and include it in the selection
when you create the entity. The centre of that brush is the hinge. The door turns about
the vertical axis unless you set `X_AXIS` or `Y_AXIS`.

The angle is in the `flags` key, not `distance` (that is Quake's mission-pack door).
`wait` defaults to 3 seconds, and `-1` keeps the door open.

```ini
{
"classname" "func_door_rotating"
"flags" "90"
"speed" "60"
"wait" "4"
"targetname" "chapel_doors"
}
```

## Double doors

Two entities, each with its own origin brush at its outer edge, and `REVERSE` set on one
of them so they swing apart. Rotating doors link like sliding ones: two that touch become
one unit, opened by either, and a `targetname`, `health` or `message` on one applies to
both.

{{< warn >}}
To keep two touching doors independent, set `DOOR_DONT_LINK` (spawnflag 4) on them. It is
on `func_door_rotating` as well as `func_door`.
{{< /warn >}}

## Making the swing mean something

For something that turns and then fires its targets, `func_angletrigger` is the entity to
look at; chaining is covered in [Chaining events, part 1](/modding/chaining-events/).
