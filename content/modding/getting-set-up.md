---
title: "Getting set up: TrenchBroom to first compile"
description: "Install the editor and compilers, configure them for Hexen II, and run your own map."
weight: 10
updated: "2026-12-11"
verified: "2026-12-11"
verifiedAgainst: "the Hexen II game code in Hexenwail, TrenchBroom 2026.2 and ericw-tools 2.0.0-alpha11 sources (no test compile)"
authors: ["Editor"]
entities: ["info_player_start", "light"]
tags: ["setup", "trenchbroom"]
---

This is the most important page on the site. If you get to the end of it you have a map
running in Hexen II, and everything else here is a refinement.

## What you need

1. Hexen II, installed, with its retail `data1` folder.
2. [TrenchBroom](/files/#trenchbroom) — the editor.
3. [ericw-tools](/files/#ericw-tools) — qbsp, vis, light.
4. An [engine](/play/engines/) to run the result.

## Configuring TrenchBroom for Hexen II

TrenchBroom ships a Hexen 2 game configuration, entity definitions (`Hexen2.fgd`)
included, so there is nothing to install. Pick **Hexen 2** when you create a map, and set
its game path once:

```
Preferences ▸ Hexen 2
  Game Path:  C:\Games\Hexen2
```

Textures come from WAD files. TrenchBroom keeps the list in the map's worldspawn `wad`
key, which is where qbsp looks for them.

{{< note >}}
The single most common mistake: pointing the game path at `data1` instead of at the folder
*containing* `data1`. TrenchBroom looks for `data1` inside the path you give it.
{{< /note >}}

## Your first room

Make a hollow box, texture it, and drop exactly one
`info_player_start` in it plus a `light`.

```ini
{
"classname" "info_player_start"
"origin" "0 0 32"
"angle" "90"
}
{
"classname" "light"
"origin" "0 0 128"
"light" "300"
}
```

## Compiling

Three tools, in order. `-hexen2` makes qbsp write a Hexen II BSP; `-extra4` makes light
average a 4×4 grid of samples per point for smoother shadows.

```sh
qbsp  -hexen2 mymap.map
vis   mymap.bsp
light -extra4 mymap.bsp
```

Copy the resulting `.bsp` into `data1/maps/` and launch with `map mymap` from the console.

## When it does not work

- **Leaked.** See [Fixing a leak](/modding/fixing-leaks/).
- **Black.** You forgot the `light` entity, or skipped the light stage.
- **Silent.** That is not a map problem — see [audio setup](/play/configuration/).
