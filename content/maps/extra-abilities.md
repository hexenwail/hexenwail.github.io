---
title: "Extra Abilities"
description: "All four classes start with a new ability, from healing to teleporting behind an opponent."
authors: ["Benjamin Ellison"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: xability.zip checksum, impulse 117 costs for all four classes at levels 1 and 2, lethal drain and archer teleport in retail Blackmarsh"
released: "1997-12-22"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["classes", "hexenc"]
download:
  filename: "xability.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/misc/xability.zip"
  size: "362,179 bytes"
  sha256: "b2effb7e060b1bfad39ee5afa7a442cc392642e076163d034674172c26b5a7ba"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/misc/xability.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/misc/xability.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/misc/xability.txt"}
---

## Trade health for mana in Blackmarsh

1. Extract `xability.zip` into a new `xability/` folder beside `data1/`.
   You need `xability/progs.dat`. Don't replace the one in `data1/`.
2. Start Hexenwail with `-noportals -game xability +skill 1 +playerclass 3 +map demo1`.
3. Stay at the start. Note the Necromancer's HP and blue mana. Open the
   console with the key below **Esc**, enter `impulse 117` and close it.
   You lose **5 HP** and gain **1 blue mana**. Green stays at zero.
   Two uses took me from **74 HP to 64** and **0 blue to 2**.

**Stop at `You are feeling lightheaded...`** At level 1, using the
ability at 5 HP killed me. You don't have to go *below* zero as the
readme suggests. At level 2 the same point of blue costs 4 HP.

## Try the other classes

Restart with a different `+playerclass` number. The following tests use
the optional cheat `impulse 9` to fill both mana pools and give all
weapons. Close the console between commands. To compare level 2, use
`impulse 40` once.

- **Paladin (1):** After `impulse 9`, enter `give h 40`, then `impulse 117`.
  HP rises to **41**. Healing costs **12 mana**, blue first. With only
  10 blue left, the next heal took all 10 and 2 green. At level 2,
  11 mana buys 2 HP.
- **Crusader (2):** `impulse 117` sets off a blast around you. It spends
  **38 blue and 38 green** even if you hit nothing. An archer right beside
  my 15-strength Crusader took no damage at level 1. At level 2 the blast
  cost 36 of each and hurt the same archer.
- **Assassin (4):** After `impulse 9`, try `impulse 117` at the start.
  `Nobody within range 100` costs nothing. Enter `notarget` to keep the
  archer still, then `setpos 132 -1396 -224 0 45 0` to face him.
  `impulse 117` puts you behind him, facing his back, for **48 blue and
  48 green**. At level 2 the jump reaches farther and costs 46 of each.
  The readme says you need clear space behind the target.

**Back to Hexen II:** quit and restart without `-game xability`.
To uninstall, remove the `xability/` folder you extracted.
