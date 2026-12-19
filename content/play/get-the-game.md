---
title: "Get the game"
description: "How to install the free Hexen II demo, where to buy the full game and what you need for Portal of Praevus."
weight: 10
updated: "2026-12-19"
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
| Original CD | depends on the pressing | — | Copy `data1`. For Hammer of Thyrion, [check for the 1.11 update](/play/engines/#cd-patch). |

"Windows only" is what the stores support. The data files themselves work with every
engine on every platform: buy on either store, then copy the files out.

**Portal of Praevus**, the 1998 mission pack, does not appear on either store page. Its
`portals/pak3.pak` comes from the mission pack's own disc.

## The free demo

Raven's November 1997 demo includes the first three levels. You can
[play in your browser](#browser) or [install it by hand on Windows](#install-the-demo-by-hand).
The [Linux ZIP](/play/engines/#linux-zip-demo) and [AppImage](/play/engines/#appimage-demo)
can download and verify the data for you. The demo cannot run mods.

### Install the demo by hand

Extract the [Windows ZIP](/files/#hexenwail)
or [Linux ZIP](/files/#hexenwail-linux) into a **new folder**, separate from
any retail game. The Windows ZIP already has a `data1` folder with a readme.
If you see `pak0.pak` or `pak1.pak` there, stop and use a fresh folder.

Save the [demo TGZ](/files/#hexen2-demo) in that folder, **beside**
`hexenwail.exe` on Windows or `linux-x86_64` on Linux. If you use the
SourceForge folder link, choose `hexen2demo_nov1997-linux-i586.tgz` even
on 64-bit Windows. The `i586` label describes the bundled Linux engine.
You only need the data.

Avoid `hexen2demo-pakfiles-1.11.tgz` for this install. It's enough for
[Hammer of Thyrion](/download/#demo-pak), but starting a map in Hexenwail
with just those files gives `PR_LoadProgs: couldn't load progs.dat`.

**Windows 10 (1803 or later) or 11:** open PowerShell in that folder and run:

```powershell
$demo = "hexen2demo_nov1997-linux-i586.tgz"
(Get-FileHash $demo).Hash
```

**Linux:** open a terminal in that folder and run:

```sh
demo="hexen2demo_nov1997-linux-i586.tgz"
sha256sum "$demo"
```

Compare the result with the [demo SHA-256](/files/#hexen2-demo). Ignore
upper and lower case, but **stop if any character differs**. In the same
window on either system, extract just the demo's `data1` folder:

```
tar -xzkf "$demo" --strip-components=1 hexen2demo_nov1997/data1
```

You should now have `data1/pak0.pak` and `data1/progs.dat`, not
`data1/data1/pak0.pak`. Double-click `hexenwail.exe` on Windows or run
`./linux-x86_64/bin/hexenwail` from the same folder on Linux, then
[start a new game](/play/engines/#first-game).

## Play in your browser {#browser}

Open [Hexenwail](https://hexenwail.github.io/hexenwail/) in a browser with
WebGL2. Use a normal window, not private browsing. Wait for the first
download to finish.

- **Free demo:** with no game data installed, Hexenwail fetches the demo
  automatically. If the download fails, try **files → Get the free demo**.
  At the play prompt, press **Enter**, then choose **Single Player → New
  Game → Paladin → Apprentice** to reach Blackmarsh.
- **Full game:** before starting, open **files → add a folder** and pick
  your [complete retail `data1` folder](#what-you-actually-need), including
  **both** `pak0.pak` and `pak1.pak`. Don't just add `pak1.pak` to the demo.
  Or use **add files** to select a ZIP containing `data1/pak0.pak`,
  `data1/pak1.pak` and the loose files. Include `portals/` alongside
  `data1/` for the expansion. Wait for **Imported**, then choose the game
  if prompted and click the view to play.

Imports stay in this browser and replace matching files. Use a clean copy
without old save folders. If you're already playing, [back up your browser
saves](/play/installing-mods/#browser-saves) before switching. You don't
need to use **remove all files & saves** to upgrade.

## What you actually need

- **Hexenwail 0.8.1.9, Bundled gamecode:** for retail Hexen II 1.11,
  copy `data1/pak0.pak` and `data1/pak1.pak`. For Portal of Praevus,
  add `portals/pak3.pak` and launch with `-portals`. If you use a ZIP,
  keep `gamecode/` on Windows or `linux-x86_64/share/` on Linux.
- **Raven's original gamecode:** copy the complete `data1` and, for the
  expansion, `portals` folders. Keep `PROGS.DAT`, `PROGS2.DAT`, `Hexen.rc`
  and the [loose text files](/play/engines/#where-the-files-go) with the paks.

On Steam the files are in the game's install folder (**Manage → Browse local files**); on
GOG, in the folder you installed to. Copy `data1` (and `portals`) next to your chosen
engine; see [Pick an engine](/play/engines/).

Have the CDs? Their audio tracks are the game's music in CD quality. Rip them and Hexenwail
plays them in place of the MIDI: see [Music from your CDs](/play/music/).

{{< warn >}}
We do not host retail game data and will not link to sites that do.
{{< /warn >}}
