---
title: "Mission Pack by Rino 2"
description: "A distracted guard gives you a chance to escape from prison. Twelve new maps lead past a broken bridge and a buried cathedral."
authors: ["Rino"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.6 Linux ZIP with retail Hexen II 1.11 and no expansion: collection checksum, opening map mappa1 and return to Blackmarsh. Later maps not tested."
released: "2010"
releaseType: "Mission pack"
engine: "Hammer of Thyrion or Portal of Praevus"
vanilla: false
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
  - {label: "Archived mpbyrino2/mission pack by rino 2.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/mpbyrino2%2Fmission%20pack%20by%20rino%202.txt"}
  - {label: "hexenworld.org collection at the Internet Archive", url: "https://archive.org/details/h2_hexenworld_dot_org_mods"}
---

Like the [first mission pack](/maps/mission-pack-by-rino/), the sequel offers two
routes to the finale. This time there are no written hints for the keys, switches and
levers.

Rino specifies **either** Hammer of Thyrion **or** the original game patched
to 1.11 with Portal of Praevus. The opening map also runs in Hexenwail
without the expansion.

## Install and play {#install-and-play}

The download and checksum cover the whole collection. Extract `mpbyrino2/`
beside the retail `data1/` folder. Keep it separate from `mpbyrino/`:
both packs have a `pak0.pak` and a `config.cfg`.

The ZIP doesn’t include the launchers named in the readme. With the Linux
ZIP unpacked beside `data1/`, run this from the folder containing `data1/`:

```sh
./linux-x86_64/bin/hexenwail -noportals -game mpbyrino2 +map mappa1
```

You should see a torch to your left and bars ahead. If you get
`Couldn't spawn server maps/mappa1.bsp`, check `path` in the console.
`mpbyrino/pak0.pak (23 files)` is the **first** pack. Check that you
extracted `mpbyrino2/pak0.pak` and included the final **2** in
`-game mpbyrino2`. The sequel’s PAK lists **13 files**.

To return to Blackmarsh, save first and enter `game data1`. Reopen the
console from the main menu and enter `map demo1`.
