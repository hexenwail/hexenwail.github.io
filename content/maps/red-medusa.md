---
title: "Red Medusa"
description: "A weaker red Medusa takes the place of the familiar green monster in the Greco-Roman hub."
authors: ["Gwar (Syrinx)"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: redmed05.zip checksum and readme, repeated monster_medusa spawns in demo1, colour and health in romeric3 compared with Raven 1.11"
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

## See the Red Medusa in Blackmarsh

1. Extract `redmed05.zip` beside `data1/`. The ZIP already contains
   `redmed/`. You should have `redmed/progs.dat` and `redmed/models/`,
   not `redmed/redmed/`. Leave `data1/` alone.
2. Start Hexenwail with `-noportals -game redmed +skill 1 +playerclass 1 +map demo1`.
3. Once you're in Blackmarsh, **don't move or turn**. Open the console
   with the key below **Esc**. Enter `notarget`, then `create monster_medusa`.
4. She's facing away from you. Enter `setpos -753 -1977 24 6 180 0`
   and close the console for a front view. Look for the red snakes
   against the stone archway.

This worked repeatedly at the starting spot. Gwar warns in `redmed05.txt`
that creating her near an obstacle can leave her hanging in midair.

**See the replacement in the campaign:** restart with `+map romeric3`
instead of `+map demo1`. In the Forum of Zeus, enter `notarget`, then
`setpos 1920 2104 24 6 45 0`. There's already a Medusa in the corner
beyond the red floor tile. Gwar finished the red variant he found in
Raven's code. On skill 1 she had **250 health** here, compared with
**700** for the original green Medusa.

**Back to Hexen II:** quit and restart without `-game redmed`. To see
Raven's green Medusa, use `-vanillaprogs` in its place and repeat the
`romeric3` steps. To uninstall, remove `redmed/`.
