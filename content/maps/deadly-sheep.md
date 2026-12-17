---
title: "Deadly Sheep"
description: "The Assassin’s crossbow fires three sheep instead of bolts."
authors: ["ColdKill", "Khan Reaper", "Morgue", "Viranith"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: spike.zip checksum, sheep and stock crossbow damage in retail Blackmarsh"
released: "1997-10"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: ["Assassin"]
tags: ["assassin", "weapons", "hexenc"]
download:
  filename: "spike.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/spike.zip"
  size: "351,864 bytes"
  sha256: "02618f36ef4e8c84ae4a7165926bb73da60362b20c83d865687197fb1ef46a24"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/spike.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/spike.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/spike.txt"}
  - {label: "idgames2 archive listing", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/"}
---

## Fire sheep at the angel in Blackmarsh

1. Extract `spike.zip` into a new `spike/` folder beside `data1/`.
   You need `spike/PROGS.DAT`. Leave the original in `data1/` alone.
2. Start Hexenwail with `-noportals -game spike +playerclass 4 +map demo1`.
3. Open the console with the key below **Esc**, enter `impulse 9` and
   close it. Wait for the weapon to come up, then press **2** for the
   crossbow. Leave the Tome of Power off.
4. From the starting spot, aim up at the angel statue to the left of the
   ramp and tap fire. Watch **three white sheep** spread out as they fly
   into the statue.

The readme calls it a bite, but the sheep are the bolts. They deal damage
on impact rather than running after a victim. With all three hits, the
statue went from 150 health to 120, just as it did with the stock crossbow.

**Back to Hexen II:** quit and restart without `-game spike`.

The date is the idgames2 archive month. The readme’s date field says only “Today”.
