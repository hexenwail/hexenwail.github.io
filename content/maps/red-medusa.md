---
title: "Red Medusa"
description: "A weaker red Medusa takes the place of the familiar green monster in the Greco-Roman hub."
authors: ["Gwar (Syrinx)"]
released: "1997-09-27"
version: "0.5"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["monsters", "hexenc", "greco-roman"]
download:
  filename: "redmed05.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/redmed05.zip"
  size: "917,011 bytes"
  sha256: "d5bdd6fb15fa50b7bd15425d1ecd5e61cd3141c662dbbe1bd30e12dccd8be738"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/monsters/redmed05.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/monsters/redmed05.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/redmed05.txt"}
---

Gwar found instructions for a red variant in the game code and completed the behaviour
and skin. Look for one in the hedge maze in `romeric1` or by the fountain in
`romeric3`.

The ZIP already contains a `redmed/` directory. Keep its subdirectories together and
use `-game redmed`. To see one without jumping ahead in the campaign, enter `create
monster_medusa` in an open space.
