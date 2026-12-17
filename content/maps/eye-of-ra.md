---
title: "The Eye of Ra"
description: "A thrown jewel rises off the ground and sweeps the room with three rotating, reflecting beams of sunlight."
authors: ["Brian “The Tick” Waak"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: eyeofra.zip checksum, pickup and reflected beams in Blackmarsh, return to stock"
released: "1997-11-15"
version: "1.0"
releaseType: "Mod"
engine: "Hexen II 1.11"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["artifacts", "hexenc"]
download:
  filename: "eyeofra.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/eyeofra.zip"
  size: "452,475 bytes"
  sha256: "f0e59d0ce06399a2b56f2fe0a1a06f242097f24859f93dec749352af82458c54"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/hexenc/weapons/eyeofra.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/hexenc/weapons/eyeofra.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/hexenc/weapons/eyeofra.txt"}
---

## Throw the Eye in Blackmarsh

1. Create `EyeOfRa/` beside `data1/`. Copy `progs.dat` from `eyeofra.zip`
   to `EyeOfRa/progs.dat` and both models to `EyeOfRa/models/`:
   `a_lasgem.mdl` is the pickup, `lasgem.mdl` the thrown Eye.
   If Hexenwail can't load `strings.txt`, check the lowercase spelling of
   your retail `data1/strings.txt`.
2. Start Hexenwail with `-noportals -game EyeOfRa +map demo1`. The
   `Server running Eye of Ra patch` message can repeat in single-player.
3. Open the console with the key below **Esc**. Enter `impulse 43` and
   close it for 20 Eyes plus the other artifacts. For one Eye instead,
   enter `create art_lasgem` and walk over the gold jewel.
4. Leave the view facing the statue and ramp. The Eye doesn't appear
   in the inventory, so enter `impulse 115` and close the console.
   Look for `19 left` after the first throw from a full supply.

Give the jewel a few seconds. It rises and bobs, sweeping three rotating
beams across the courtyard. They bounce off walls but spare the thrower.
Waak didn't test multiplayer.

**Back to Hexen II:** quit and restart without `-game EyeOfRa`.
