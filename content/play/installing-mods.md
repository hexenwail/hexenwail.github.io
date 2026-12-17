---
title: "Installing mods and map packs"
description: "Where files go, what -game does, and why a mod that 'does nothing' is in the wrong folder."
weight: 50
updated: "2026-12-17"
verified: "2026-12-11"
---

A mod is a folder next to `data1`, in your Hexen II folder. It holds the mod's own maps,
models, sounds and usually its own `progs.dat` (the game code).

```
Hexen II/
├── data1/             ← complete base game, including loose files
├── portals/           ← complete Portal of Praevus installation
└── privhold/          ← a mod
    ├── maps/
    └── progs.dat
```

There are two ways to start it:

- **From the menus** (Hexenwail): **Mods**, on the main menu, lists every mod folder it
  finds and switches to the one you pick.
- **From the command line**, which works in every engine:

```sh
hexenwail -game privhold
```

`-mod privhold` means the same in Hexenwail. When a mod is loaded, Hexenwail also loads
Portal of Praevus underneath it if you have it, because many mods were built on it; add
`-noportals` to leave it out.

## A single map

Many downloads are one map, not a whole mod: a `.bsp` file, sometimes with a `.lit` beside
it. Put it in `data1/maps/` (or in a mod's `maps/` folder, if it was made for that mod) and
start it from the console:

```
map mapname
```

In Hexenwail it also appears in the map browser, which lists every map the engine can find
with its title: type `menu_maps` in the console, or, in builds from December 2026 on, pick
**Single Player → Levels**.

## Why nothing happened

- **You extracted into `data1` instead of beside it.** The mod's folder must sit next to
  `data1`, not inside it.
- **The archive had a folder inside a folder**, so you have `privhold/privhold/maps/`. Move
  the inner folder up a level.
- **The mod is a single map**, which needs `map <name>` from the console rather than `-game`;
  see above.
- **The mod needs Portal of Praevus** and you do not have `portals/pak3.pak`.
- **The mod needs the full game.** The free 1997 demo cannot run mods; the engine says so:
  "You must have the full version of Hexen II to play modified games".

## Where your saves go

Saves, `config.cfg` and screenshots go to your user directory. On
[Windows](https://github.com/hexenwail/hexenwail/blob/0.8.1.3/engine/hexen2/sys_win.c)
that's usually the game folder itself:

| System | User directory |
|---|---|
| Linux | `~/.local/share/hexen2/`, or `~/.hexen2/` if you already have one |
| Windows | the folder you start it from, normally the one `hexenwail.exe` is in |

Each mod gets its own subfolder there, so a mod's saves never mix with the base game's.
