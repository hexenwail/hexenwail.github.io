---
title: "Chaining events, part 1"
description: "Building multi-step sequences out of buttons, triggers and angle checks — no HexenC required."
weight: 50
updated: "2026-12-11"
verified: "2026-12-11"
verifiedAgainst: "the Hexen II game code in Hexenwail (buttons.hc, misc.hc), source only (no test map)"
authors: ["Editor"]
entities: ["func_button", "func_angletrigger", "func_pressure", "trigger_once", "func_rotating", "func_train_mp"]
tags: ["no-coding", "logic"]
---

Hexen II gives you enough brush-entity logic to build real sequences without touching HexenC.

## The primitives

| Entity | Fires when |
|---|---|
| `func_button` | touched, or shot if it has `health` (`FIREONLY`: only shot) |
| `func_pressure` | the things on it weigh at least its `mass` (a player is about 60–80) |
| `func_angletrigger` | its own turn ends at the angle in `mangle` |
| `trigger_once` | the player enters the volume, once |

`func_angletrigger` is the part Quake mappers have not met. It is a brush that turns
`cnt` degrees each time it is triggered, about the vertical axis unless `X_AXIS` or
`Y_AXIS` is set, and fires its own targets when a turn ends at `mangle`, an angle relative
to the world. It fires them again when it next turns away from that angle.

## A three-step chain

A button turns a statue a quarter turn each press. Two quarter turns from its start it
faces the way the puzzle wants, and the portcullis opens:

```ini
{
"classname" "func_button"
"target" "statue"
}
{
"classname" "func_angletrigger"
"targetname" "statue"
"cnt" "90"
"mangle" "0 180 0"
"target" "portcullis_raise"
}
{
"classname" "func_door"
"targetname" "portcullis_raise"
"angle" "-1"
"wait" "-1"
}
```

The statue needs an origin brush, like a [rotating door](/modding/rotating-doors/). Turn it
past the angle and the portcullis is used again; give the door `"wait" "-1"` and a second
use does nothing, or leave the default wait and it closes. Part 2 covers the cases where this
stops being enough and you do have to recompile `progs.dat`.
