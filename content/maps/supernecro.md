---
title: "SuperNecro"
description: "The Necromancer fires faster without spending mana."
authors: ["JFK"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: SuperNecro1.zip checksum, Raven Staff and Bone Shard mana in retail Blackmarsh"
released: "1997-09-22"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: ["Necromancer"]
tags: ["necromancer", "weapons", "hexenc"]
download:
  filename: "SuperNecro1.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/SuperNecro1.zip"
  size: "358,136 bytes"
  sha256: "f6a329cfd6ae864680852ae055fdad86c37218d4b26707ec5016a6f71aec4fd8"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/SuperNecro1.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/SuperNecro1.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/SuperNecro1.txt"}
---

## Try rapid fire in Blackmarsh

1. Extract `SuperNecro1.zip` into a new `snecro/` folder beside `data1/`.
   You need `snecro/progs.dat`. Don't replace the one in `data1/`.
2. Start Hexenwail with `-noportals -game snecro +playerclass 3 +map demo1`.
   If you see `Host_LoadStrings: couldn't load strings.txt`, restore the
   retail `strings.txt` in `data1/`.
3. Open the console with the key below **Esc**, enter `impulse 9` and
   close it. Wait for the winged Raven Staff to come up.
4. Aim at the statue and hold fire. The staff fires repeatedly while
   **both mana counters stay full**. Press **3** to try Bone Shard:
   the volleys leave your green mana untouched.

Playing without the cheat? Pick up the weapon and enough mana for one
normal shot. The mod still checks that you can afford it.

**Back to Hexen II:** quit and restart without `-game snecro`.
