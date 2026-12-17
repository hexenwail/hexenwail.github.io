---
title: "Spiders!"
description: "Bigger spiders in Blackmarsh and beyond. The patch changes the small red and yellow varieties, not the large ones."
authors: ["Blaine Baker"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: bigspdrs.zip checksum and readme, small spiders in demo1 and village3 and large spiders in cath and castle5 compared with Raven 1.11"
released: "1997-09"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["monsters", "spiders", "hexenc"]
download:
  filename: "bigspdrs.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/bigspdrs.zip"
  size: "351,195 bytes"
  sha256: "2ea53442a82eba7eef578bccd0098eb5e4340b97ae9fe8b60ac8f0c20f5b8609"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/monsters/bigspdrs.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/monsters/bigspdrs.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/bigspdrs.txt"}
  - {label: "idgames2 archive listing", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/"}
---

## See a bigger spider in Blackmarsh

1. Download `bigspdrs.zip`. Despite what `SPIDERS.TXT` says, `spiders.zip`
   is [Arachnophobia](/maps/arachnophobia/), the mod where spiders follow you.
2. Make a new `bigspdrs/` folder beside `data1/`. Extract `PROGS.DAT` into
   it and rename the file to lowercase: `bigspdrs/progs.dat`. Leave
   `data1/` alone.
3. Start Hexenwail with `-noportals -game bigspdrs +skill 1 +playerclass 1 +map demo1`.
4. Once you're in Blackmarsh, open the console with the key below **Esc**.
   Enter `notarget` to keep the spiders still, then `setpos 116 -1810 208 12 90 0`.
   Close the console. Look straight ahead at the yellow spider on the
   patterned floor, just to the right of the flame.

For a pair of red spiders, restart with `+map village3` instead of
`+map demo1`. Enter `notarget`, then `setpos 380 -396 376 12 180 0`.
Look along the wall beside the crate.

**Only the small varieties changed.** I saw enlarged yellow and red
spiders at those spots, but even side by side they varied in size.
Their collision boxes stayed the same. The large yellow spiders in
`cath` and large red ones in `castle5` kept their usual scale.

**Back to Hexen II:** quit and restart without `-game bigspdrs`.
For a direct comparison with Raven's original game, use `-vanillaprogs`
in its place and repeat the same steps. To uninstall, remove `bigspdrs/`.

Baker made the patch at TraderX's request and warns that a crowd of
enlarged spiders may slow the game down.

The readme is undated. The month listed here comes from the idgames2 archive.
