---
title: "Super Gauntlets"
description: "The Paladin’s gauntlets spend blue mana automatically on a hit. Spiders have less health."
authors: ["Stephen R Bradley"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: sprgnth2.zip checksum, Paladin hits and misses against stock in retail Blackmarsh"
released: "1997-11"
releaseType: "Mod"
engine: "Hexen II 1.11"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: ["Paladin"]
tags: ["paladin", "weapons", "spiders", "hexenc"]
download:
  filename: "sprgnth2.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/sprgnth2.zip"
  size: "699,614 bytes"
  sha256: "d9ca5c0c822882a4f3a3b12882682f930aa4ab9e56b367a6fe1c20f69a440833"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/sprgnth2.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/sprgnth2.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/sprgnth2.txt"}
  - {label: "idgames2 archive listing", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/"}
---

## Punch a tree in Blackmarsh

1. Extract `sprgnth2.zip` into a new `superg/` folder beside `data1/`.
   Check for `superg/PROGS.DAT`. Skip `CONFIG.CFG` to keep your controls:
   the author bound the left mouse button to walk forward.
2. Start Hexenwail with `-noportals -game superg +playerclass 1 +map demo1`.
   If you see `Host_LoadStrings: couldn't load strings.txt`, restore the
   retail `strings.txt` in `data1/`.
3. Open the console with the key below **Esc**, enter `impulse 9` and
   close it. Wait for the Purifier to come up, then press **1** for
   the gauntlets.
4. Swing at thin air. Your mana stays put. Now walk up to the tree to
   the left of the angel statue and punch the trunk. Look for a **blue
   flash** and a drop of **one blue mana**. Stock gauntlets spend none.

Without the cheat, pick up some blue mana. The stronger punch kicks in
automatically when you hit something that can take damage. It deals
roughly twice the normal damage. With no blue mana you still punch
normally. An active Tome of Power takes over and spends no mana.

**Back to Hexen II:** quit and restart without `-game superg`.

The readme is undated. The month listed here comes from the idgames2 archive.
