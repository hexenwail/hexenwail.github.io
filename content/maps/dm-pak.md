---
title: "DM pak for Hexen II"
description: "Five deathmatch arenas numbered n1 through n5, from dm1 to Meso Horror."
authors: ["nihil"]
released: "1998-01-08"
releaseType: "DM"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Deathmatch"]
classes: []
tags: ["deathmatch", "map-pack"]
download:
  filename: "h2ndm.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/levels/deathmatch/h2ndm.zip"
  size: "751,872 bytes"
  sha256: "d24e19532ca8073eb982e24fb1ecd0449eaa4f6e69fb9ecd51a462987241202b"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/levels/deathmatch/h2ndm.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/levels/deathmatch/h2ndm.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/levels/deathmatch/h2ndm.txt"}
---

## Install and play {#install-and-play}

These five arenas are for **Hexen II deathmatch**, not single-player or co-op.
The host and every player need the pack and a complete retail `data1` folder,
including the loose `PROGS.DAT`. No expansion or separate gameplay mod is needed.

1. Create `ndm` **beside** `data1`, not inside it.
2. Extract only `PAK0.PAK` from `h2ndm.zip` into `ndm`. **Never replace
   `data1/pak0.pak`**: that's part of the original game.
3. On a case-sensitive filesystem, rename the extracted file to `ndm/pak0.pak`.
   With the ZIP's uppercase name, Hexenwail on Linux reported
   `Couldn't spawn server maps/n1.bsp`. Skip `H2NDM.BAT`; it calls the old `h2` executable.

### Host a match

From the extracted Linux release folder, run this for a four-slot game on
your own machine. Replace `"$HOME/hexen2"` with the folder containing both
`data1` and `ndm`. The host plays in one of the slots.

```sh
./linux-x86_64/bin/hexenwail -basedir "$HOME/hexen2" -noportals -game ndm \
  -listen 4 -ip 127.0.0.1 +deathmatch 1 +coop 0 +map n1
```

Choose the arena by changing the last word. Use the **map ID**, not the
title: `dm1` is the title of `n1`. To start a fresh match during play, open
the host console with `~` and enter the command below. Guests may need to rejoin.

| Map ID | Arena | Host console |
| --- | --- | --- |
| `n1` | dm1 | `map n1` |
| `n2` | Angel... heh | `map n2` |
| `n3` | Arena | `map n3` |
| `n4` | crap | `map n4` |
| `n5` | Meso Horror | `map n5` |

### Join the host

To try a second player on the same machine, leave the host running and use
another terminal. Give the guest a separate settings folder:

```sh
./linux-x86_64/bin/hexenwail -basedir "$HOME/hexen2" -userdir "$HOME/ndm-guest" \
  -noportals -game ndm -ip 127.0.0.1 +name guest +connect h2://127.0.0.1:26900
```

Enter `status` in the console to check the map and player count. For a LAN
match, replace `127.0.0.1` in the host command with the host's LAN address.
On each guest machine, omit `-ip 127.0.0.1` and use the host's LAN address
in `+connect`.

Tested with Hexenwail 0.8.1.6 on Linux (Xvfb, llvmpipe): the host entered
all five arenas, and a second player joined over loopback and respawned on `n1`.
