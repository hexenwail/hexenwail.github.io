---
title: "The Orb of the Meek"
description: "Shrink opponents and their weapons, then get close enough to crush them before they recover."
authors: ["Brian “The Tick” Waak"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: orbmeek.zip checksum, orb pickup and self-shrink from a throw in retail Blackmarsh"
released: "1997-11-09"
version: "0.7"
releaseType: "Mod"
engine: "Hexen II 1.07"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["artifacts", "hexenc"]
download:
  filename: "orbmeek.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/orbmeek.zip"
  size: "577,602 bytes"
  sha256: "9529d7631e76090922e71d6000db2ac4410bfd3d3a81af9cdca3552838f0527b"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/orbmeek.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/orbmeek.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/orbmeek.txt"}
---

## Shrink yourself in Blackmarsh

1. Extract `orbmeek.zip` into a new `orbmeek/` folder beside `data1/`.
   On Linux, rename `Models/` to `models/` inside `orbmeek/`. Keep
   `progs.dat` and both models in the mod folder, not in `data1/`.
2. Start Hexenwail with `-noportals -game orbmeek +playerclass 1 +map demo1`.
   Stay where you start, facing the statue.
3. Open the console with the key below **Esc**, enter `impulse 43` and
   close it. This gives you all artifacts, including 20 orbs. The orb
   has no inventory icon.
4. Open the console again, enter `impulse 115` and close it. Watch for
   **19 left**. Stand still as the orb rises by the statue and bursts.
   Your view drops to the cobblestones and your health falls to a quarter
   of normal. The spell lasts about 30 seconds.

To try the effect without throwing an orb, enter `impulse 15`.

For a single pickup instead, enter `create art_shrink` and walk into the
white orb. Throw it with `impulse 115` and back away to avoid the blast.
While full-sized, walk over a shrunken enemy on the ground to crush it.

Waak's warning about this **1.07** build applies to the original Hexen II
**1.09 and 1.11 executables**. Hexenwail ran the supplied `progs.dat`
without an executable swap. The single-player test covered pickup,
throwing and shrinking yourself, not crushing enemies or multiplayer.

**Back to Hexen II:** quit and restart without `-game orbmeek`.
