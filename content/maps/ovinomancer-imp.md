---
title: "Ovinomancer Imp"
description: "The Imp Lord summoned by a Summoning Stone gains a third attack: turning enemies into sheep."
authors: ["Brian “The Tick” Waak"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: ovinoimp.zip checksum, OvinoImp.txt, imp.hc and sheep.hc, Stone pickup and Imp Lord polymorph in retail Plaza of the Sun"
released: "1997-10-23"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["monsters", "hexenc", "polymorph"]
download:
  filename: "ovinoimp.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/ovinoimp.zip"
  size: "373,255 bytes"
  sha256: "29bea07cba1f1dc36e56502ad9f444092da5385d0f9efabc30cd4b96c3ff705c"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/monsters/ovinoimp.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/monsters/ovinoimp.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/monsters/ovinoimp.txt"}
---

## Summon the Imp Lord in the Plaza of the Sun {#summon-the-imp}

1. Extract `ovinoimp.zip` into a new `OvinoImp/` folder beside `data1/`.
   Check for `OvinoImp/progs.dat`. The two `.hc` files are source code;
   you don't need to compile them.
2. Start Hexenwail with `-noportals -game OvinoImp +skill 1 +playerclass 1 +map meso2`.
3. Open the console with the key below **Esc**. Enter `notarget` so the
   monsters leave you alone, then `setpos -192 1760 0 0 90 0`. Close the
   console. You should have picked up the **Stone of Summoning**. Look
   for its gold icon in the centre of the status bar.
4. Face the mask between the two doorways and press **Enter** once.
   The Stone lands on the floor and the icon disappears.
   Watch the red, winged Imp Lord fight the were-jaguars. Let it do the
   shooting. You don't need a Seal of the Ovinomancer.

I saw the Imp Lord fire five shots in a fan and turn a were-jaguar into
a sheep. **It isn't every third attack.** Waak's `imp.hc` gives each
ranged attack roughly a one-in-three chance of polymorph; the other
choices are fire and ice. If the enemies die first, enter `map meso2`
and repeat from step 3.

Enter `notarget` again to let monsters see you.

**Back to Hexen II:** quit and restart without `-game OvinoImp`. To
uninstall, remove only the `OvinoImp/` folder you extracted.
