---
title: "Mission Pack by Rino"
description: "Twenty-two small medieval maps with Italian clues, puzzles and a choice of routes to the last level."
authors: ["Rino"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.6 Linux ZIP with retail Hexen II 1.11: collection checksum, opening map rinoxxx and return to Blackmarsh. Later maps not tested."
released: "2010"
releaseType: "Mission pack"
engine: "Hexen II 1.11"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["medieval", "puzzles", "branching"]
download:
  filename: "h2_hexenworld_dot_org_mods.zip"
  primary: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip"
  size: "136,241,968 bytes"
  sha256: "41f45325d80d517ec3784f05ad2fc9ade145fab65e43009615e8a805d0bd6005"
sources:
  - {label: "Archived mpbyrino/mission pack by rino.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/mpbyrino%2Fmission%20pack%20by%20rino.txt"}
  - {label: "hexenworld.org collection at the Internet Archive", url: "https://archive.org/details/h2_hexenworld_dot_org_mods"}
---

A teleporting fountain, a courtyard with a guillotine and a wizard’s throne room are
among the landmarks. Rino built these maps in Hexmaker in 1998 and 1999.

The date is for the web release. Rino also credits an earlier appearance on the CD with
issue 70 of the Italian magazine *TGM* in 1999.

## Install and play {#install-and-play}

The download and checksum cover the whole collection. The batch file in
Rino’s instructions is missing from the ZIP. You can start the first map
directly in Hexenwail.

1. Extract `mpbyrino/` beside the retail `data1/` folder. Keep
   `mpbyrino/strings.txt` with `mpbyrino/pak0.pak` for the Italian clues.
   The [sequel](/maps/mission-pack-by-rino-2/#install-and-play) has its
   own `pak0.pak`. Never merge the folders or overwrite the retail PAK.
2. With the Linux ZIP unpacked beside `data1/`, run this from the folder
   containing `data1/`:

   ```sh
   ./linux-x86_64/bin/hexenwail -noportals -game mpbyrino +map rinoxxx
   ```

You start outdoors facing a rock wall, with a bare tree on the right.
If you get `Couldn't spawn server maps/rinoxxx.bsp`, check `path` in the
console. Look for `mpbyrino/pak0.pak (23 files)`. If you see
`mpbyrino2/pak0.pak (13 files)` instead, you’ve selected the sequel.
Relaunch with the command above.

To go back, save first and enter `game data1` in the console. When the
main menu appears, reopen the console and enter `map demo1` for Blackmarsh.
