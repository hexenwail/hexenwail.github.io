---
title: "Get the game"
description: "Where to buy Hexen II and Portal of Praevus, and what each package actually contains."
weight: 10
updated: "2026-12-17"
verified: "2026-12-11"
---

You can start with the [free demo](#the-free-demo). For the full game you need
the retail data files. No source port ships them, and neither do we.

## Storefronts

Checked on 2026-12-11. Prices change; the store page is the authority.

| Where | What the page sells | Price | Notes |
|---|---|---|---|
| [Steam](https://store.steampowered.com/app/9060/HeXen_II/) | "HeXen II" | $4.99 | Windows only, as sold. The page does not mention Portal of Praevus. |
| [GOG](https://www.gog.com/en/game/hexen_ii) | "Hexen II" | $4.99 | DRM-free, Windows only, as sold. The page does not mention Portal of Praevus, and buyers' reviews say it is not included. |
| Original CD | depends on the pressing | — | `data1` is all you need off the disc. |

"Windows only" is what the stores support. The data files themselves work with every
engine on every platform: buy on either store, then copy the files out.

**Portal of Praevus**, the 1998 mission pack, does not appear on either store page. Its
`portals/pak3.pak` comes from the mission pack's own disc.

## The free demo

Raven's November 1997 demo has the first three levels. The Hexenwail ZIPs for
[Windows](/play/engines/#windows-demo) and [Linux](/play/engines/#linux)
include a helper that downloads and verifies the demo. The AppImage takes
`--get-demo`, and the [browser version](https://hexenwail.github.io/hexenwail/)
fetches it for you on the first visit. The demo cannot run mods.

## What you actually need

- **Base game:** the complete `data1` folder. Keep `PROGS.DAT`, `PROGS2.DAT`,
  `Hexen.rc` and `Strings.txt` alongside `pak0.pak` and `pak1.pak`. The paks
  alone can get you to a menu but cannot start a map.
- **Portal of Praevus:** the complete `portals` folder, including `pak3.pak`
  and its own `progs.dat`, next to `data1`.

On Steam the files are in the game's install folder (**Manage → Browse local files**); on
GOG, in the folder you installed to. Copy `data1` (and `portals`) next to your chosen
engine; see [Pick an engine](/play/engines/).

Have the CDs? Their audio tracks are the game's music in CD quality. Rip them and Hexenwail
plays them in place of the MIDI: see [Music from your CDs](/play/music/).

{{< warn >}}
We do not host retail game data and will not link to sites that do.
{{< /warn >}}
