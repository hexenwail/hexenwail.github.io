---
title: "EidoFix"
description: "A fix for a stalled fight with Eidolon in the original campaign."
authors: ["Rob “Ambo” Hill"]
released: "1997-11-21"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II 1.11"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["hexenc", "bug-fix"]
download:
  filename: "eidofix.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/misc/eidofix.zip"
  size: "342,090 bytes"
  sha256: "bad04c263865d4a37f5327dffdad84fe9c281a1df6b556352b6a9838cfafe08c"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/misc/eidofix.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/misc/eidofix.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/misc/eidofix.txt"}
---

Hill describes a problem where Eidolon freezes after the player destroys the Chaos
Sphere. This patch targets the retail 1.11 game.

The ZIP provides `progs2.dat` for the boss encounter. Extract into a separate
`eidofix/` folder and use `-game eidofix` rather than replacing files in `data1/`.
