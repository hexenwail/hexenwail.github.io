---
title: "Arachnophobia"
description: "Call a small yellow spider to follow you around Blackmarsh. Sometimes you get two."
authors: ["Ryan “Reven” Wetherill"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: spiders.zip checksum and Spiders.txt, impulse 120 and Paladin follower movement in retail Blackmarsh"
released: "1997-09-24"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["monsters", "spiders", "hexenc"]
download:
  filename: "spiders.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/spiders.zip"
  size: "397,167 bytes"
  sha256: "a4827ed8d020b0738a030cb9011e5aa0575339fcc86fe51b9be0b9f92d835cb9"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/monsters/spiders.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/monsters/spiders.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/spiders.txt"}
---

## Summon a spider in Blackmarsh

1. Extract `spiders.zip` into a new `arachno/` folder beside `data1/`.
   Check for `arachno/progs.dat`. Don't overwrite `data1/` or the folder
   for [Blaine Baker’s Spiders!](/maps/spiders/), which makes spiders bigger.
2. Start Hexenwail with `-noportals -game arachno +skill 1 +playerclass 1 +map demo1`.
3. At the start, open the console with the key below **Esc**, enter
   `impulse 120` **once** and close it. Look down for a small yellow
   spider. The message is `Summoning a Spider`, even when two appear.
4. Keep facing the starting direction. Walk forward for about a second
   and a half, pause for a couple of seconds, then back up toward the
   start. Stop and watch the ground in front of you.

My Paladin’s spider followed him out and back, catching up within a few
seconds without costing him any HP. On another run two appeared and
stacked on top of each other. If they stand still, **walk past them**.
Backing away immediately left both at the spot where they appeared.

**Stick to flat ground and one summon.** Wetherill warns that spiders
can get stuck in walls, slopes or each other, and too many can crash the
game. His readme says they live about five minutes, occasionally give
1 XP and don't attack ordinary monsters. It also notes Necromancer
changes and the removal of the Cosmos cheat.

**Back to Hexen II:** quit and restart without `-game arachno`.
To uninstall, remove only the `arachno/` folder you extracted.
