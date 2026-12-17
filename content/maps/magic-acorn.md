---
title: "Magic Acorn"
description: "Plant a short-lived tree to block a doorway, delay a pursuer or reach a ledge."
authors: ["Brian “The Tick” Waak"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: acorn.zip checksum, pickup and tree growth in Blackmarsh, return to stock"
released: "1997-12-03"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II 1.11"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["artifacts", "hexenc"]
download:
  filename: "acorn.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/misc/acorn.zip"
  size: "427,508 bytes"
  sha256: "c3a6cd7b0947857c5377be9a395162bf9766450749bd648b7d769bad4a05599a"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/misc/acorn.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/misc/acorn.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/misc/acorn.txt"}
---

## Plant a tree in Blackmarsh

1. Create `Acorn/` beside `data1/`. Extract `progs.dat` and
   `models/a_acorn.mdl` from `acorn.zip` into it. You should have
   `Acorn/progs.dat` and `Acorn/models/a_acorn.mdl`. If Hexenwail can't
   load `strings.txt`, check the lowercase spelling of `data1/strings.txt`.
2. Start Hexenwail with `-noportals -game Acorn +map demo1`. Turn left
   toward the open paving between the arch and the gravestones.
3. Open the console with the key below **Esc**, enter `impulse 43` and
   close it to get 20 acorns along with the other artifacts. For just one,
   use `create art_acorn` instead and walk over the pickup.
4. The acorn has no inventory slot. Enter `impulse 115` and close the
   console to throw one. `19 left.` confirms the first throw from a full
   supply. Green sparks mark where the tree will grow.

Throw straight at the statue base and the acorn can turn back into a
pickup. Collect it and try open ground. For a lift, walk onto the sprout
as it grows. The tree eventually withers.

**Back to Hexen II:** quit and restart without `-game Acorn`.
