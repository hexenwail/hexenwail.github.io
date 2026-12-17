---
title: "Ahumado’s Skull"
description: "Skull won’t fight just anyone. Earn a duel by bringing him the skull of Ahumado, who camps in the Blue Mountains."
authors: ["Jan M. Pear"]
released: "1998-07-24"
releaseType: "Episode"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["medieval", "egyptian", "quest"]
download:
  filename: "ahumado.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/levels/a-c/ahumado.zip"
  size: "1,868,919 bytes"
  sha256: "a14b5d589c9a9d7f887c2f10735d2ff868c304a7a0dc5977e5297e45a454625c"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/levels/a-c/ahumado.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/levels/a-c/ahumado.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/levels/a-c/ahumado.txt"}
---

The first of two maps leads from a castle into the mountains. The second trades the
castle for Egyptian architecture. Pear added custom sounds and a separate set of
messages. Neither map has difficulty settings.

## Install and play {#install-and-play}

These Linux steps assume the full game is in `~/hexen2/data1/` and the ZIP is
in `~/Downloads/`. Run them from the unpacked Hexenwail release directory.
Keep `ahumado/` **beside** `data1/`: the ZIP has its own `pak0.pak`, `progs.dat`
and `strings.txt`. Never extract it over the retail files.

```sh
mkdir "$HOME/hexen2/ahumado" &&
  unzip "$HOME/Downloads/ahumado.zip" -d "$HOME/hexen2/ahumado"
```

Start directly on the first map as the Paladin (`+playerclass 1`):

```sh
./linux-x86_64/bin/hexenwail -basedir "$HOME/hexen2" \
  -noportals -game ahumado +playerclass 1 +map map1
```

On Hexenwail 0.8.1.6 the console repeatedly warned about `ambience/crickets.wav`.
The PAK calls it `crkets.wav`. The warning didn’t block the opening puzzle.

## Find the secret switch

1. Walk up to the plaque to read Skull’s challenge. Turn around, pass between
   the benches and take the left passage with the blue vials.
2. In the room ahead, go around the **right end of the barrel rack**, by the
   painted urn. Save here. Face the narrow wooden end and keep walking into it
   to push the rack toward the potted plant.
3. As you drop through the exposed floor, strafe right into the tunnel. Don’t
   linger in the shaft: the lift can crush you.
4. Follow the tunnel past the Torch. Turn left for the Stone of Summoning,
   then right at the end. Walk past the Glyph of the Ancients into the pale
   square button. The message “You hear a door open above you” confirms it worked.
