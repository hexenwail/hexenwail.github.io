---
title: "Ominous Inaugural"
description: "The MarTim team’s first Hexen II level: a medieval deathmatch map for two to four players."
authors: ["Tim van Hal", "Marco van Schriek", "Roel Tiemessen"]
released: "1997-11"
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux: ZIP checksum, lowercase map install and two players in a four-slot Hexen II deathmatch over loopback. LAN play and the reported fountain bug were not tested."
releaseType: "DM"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Deathmatch"]
classes: []
tags: ["medieval", "deathmatch", "debut"]
download:
  filename: "martimh1.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/levels/deathmatch/martimh1.zip"
  size: "321,382 bytes"
  sha256: "76f5a5a9f1bac2313ac8866b054622135a49c33ce47565d114a88cb9f037ed8f"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/levels/deathmatch/martimh1.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/levels/deathmatch/martimh1.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/levels/deathmatch/martimh1.txt"}
  - {label: "idgames2 archive listing", url: "https://www.quaddicted.com/files/idgames2/hexen2/levels/deathmatch/"}
---

Ominous Inaugural is the MarTim team’s first Hexen II level, a medieval
arena for **two to four players**. Tim van Hal built it around a central
courtyard, with Marco van Schriek and Roel Tiemessen on design. It’s for
deathmatch only, not single-player or co-op.

The readme is undated. The month listed here comes from the idgames2 archive.

## Install and play {#install-and-play}

The host and every guest need [retail Hexen II](/play/engines/#where-the-files-go).
Save any game in progress and close Hexenwail before starting.

1. Create `maps` inside `data1` if it doesn’t exist.
2. Extract `MARTIMH1.BSP` from `martimh1.zip` into that folder. On Linux,
   rename the whole filename, including the extension, to lowercase:
   `data1/maps/martimh1.bsp`.

### Host a match

From the extracted Linux release folder, run this for a local game.
Replace `"$HOME/hexen2"` with the folder **containing** `data1`.
The host takes one of the four slots.

```sh
./linux-x86_64/bin/hexenwail -basedir "$HOME/hexen2" -noportals \
  -listen 4 -ip 127.0.0.1 -port 47910 +deathmatch 1 +coop 0 +map martimh1
```

### Join the host

Leave the host running. For a second player on the same computer, open
another terminal in the release folder and use a separate settings folder:

```sh
./linux-x86_64/bin/hexenwail -basedir "$HOME/hexen2" -noportals \
  -userdir "$HOME/martimh1-guest" -ip 127.0.0.1 +name guest +connect h2://127.0.0.1:47910
```

For a [LAN match](/play/multiplayer/#lan-coop), replace `127.0.0.1` in
the host command with the host’s LAN address. On other computers, omit
`-ip 127.0.0.1` and use that LAN address in `+connect`. Keep UDP port
`47910` on both ends.

Once both players are in, open the console with `~` and enter `status`.
Look for `map: martimh1` and `players: 2 active (4 max)`.

### Find your bearings

If you spawn on the wooden gallery with the drop on your right, follow
the left wall toward the torches for green mana. Turn around at the spawn
point instead if you need health: three pickups sit behind you.

The authors list the courtyard fountain under **Known Bugs** in
`MARTIMH1.TXT` but don’t describe the symptoms.
