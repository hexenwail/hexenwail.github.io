---
title: "Lightning Sorcery"
description: "Lightning replaces the Necromancer’s Bone Shards attack."
authors: ["Matt “punk” Wright"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: lightng.zip checksum, slot 3 lightning and stock Bone Shard in retail Blackmarsh"
released: "1997-09"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: ["Necromancer"]
tags: ["necromancer", "weapons", "debut", "hexenc"]
download:
  filename: "lightng.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/lightng.zip"
  size: "354,770 bytes"
  sha256: "3d476971369c9ff4e9dd1c7f8e32a899a407d3eea0545000f359749c7da37430"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/lightng.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/lightng.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/lightng.txt"}
  - {label: "idgames2 archive listing", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/"}
---

## Cast lightning in Blackmarsh

1. Extract `lightng.zip` into a new `lightng/` folder beside `data1/`.
   Check the spelling: `lightng/progs.dat`, not `lightning/progs.dat`.
2. Start Hexenwail with `-noportals -game lightng +playerclass 3 +map demo1`.
   If you see `Host_LoadStrings: couldn't load strings.txt`, restore the
   retail `strings.txt` in `data1/`.
3. Open the console with the key below **Esc**, enter `impulse 9` and
   close it. Wait for the winged Raven Staff, then press **3** to
   bring up the open spellbook.
4. Fire at the statue by the ramp. **Bright blue arcs** replace the
   flying bone shards. The spell still spends green mana.

**Back to Hexen II:** quit and restart without `-game lightng`.

This was Wright’s first Hexen II mod. The release month comes from
the idgames2 archive, not the undated readme.
