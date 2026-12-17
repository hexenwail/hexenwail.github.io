---
title: "Weapon Leech"
description: "Power up your weapons on demand, at the cost of the experience you need for the next level."
authors: ["Scytale"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: leech.zip checksum, Warhammer toggle and XP costs, level 2 and crossbow volleys in retail Blackmarsh"
released: "1997-09-25"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["weapons", "hexenc"]
download:
  filename: "leech.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/leech.zip"
  size: "359,696 bytes"
  sha256: "8d3fa967c506902859a75ad4a68b06520e645824d81da117a16191aa0e59ed3d"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/leech.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/leech.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/leech.txt"}
---

## Throw the Warhammer in Blackmarsh

1. Extract `leech.zip` into a new `leech/` folder beside `data1/`.
   You need `leech/progs.dat`. Don't replace the one in `data1/`.
2. Start Hexenwail with `-noportals -game leech +playerclass 2 +map demo1`.
   If you see `Host_LoadStrings: couldn't load strings.txt`, restore the
   retail `strings.txt` in `data1/`.
3. Open the console with the key below **Esc**, enter `impulse 50` and
   close it. Look for `Weapon Leeching *ON*`.
4. From the starting spot, tap fire at the statue. The Crusader's hammer
   flies out and comes back. Hold **Tab** to check **EXP**. You start at
   zero, the first throw is free and a second throw takes you to **−1**.
5. Enter `impulse 50` again for `Weapon Leeching *OFF*`. The hammer
   swings instead of flying and your EXP stays put.

**To watch the cost climb**, start fresh and enter the optional cheat
`impulse 52` once before switching leeching on. Close the console between
commands. Your Crusader now shows **67 EXP**. Three throws, waiting for
each return, leave **67, 66, then 64**. Switching off and back on doesn't
reset the price. Don't count on a free throw after leveling up, either.
In a separate test the first throw at level 2 took EXP from **1209 to
1207**, despite the readme's promise of a reset to zero.

The Assassin pays once per crossbow volley, not per bolt. Melee swings
only count against targets you can damage. The Crusader's SunStaff drains
XP as it fires without raising the price of the next throw.

**Back to Hexen II:** quit and restart without `-game leech`.
