---
title: "Buried Spire"
description: "A solo level Jeremy Statz cut from Portal of Praevus and finished separately. Requires the expansion."
authors: ["Jeremy “Terata” Statz"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.8 on Linux with retail Portal of Praevus: ZIP checksum, Demoness start and first archer encounter on skill 1. Not a full playthrough."
released: "1998-06"
releaseType: "Single map"
engine: "Hexen II: Portal of Praevus"
vanilla: true
needsPraevus: true
modes: ["Single-player"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Demoness"]
tags: ["expansion"]
download:
  filename: "buriedspire.zip"
  primary: "https://www.quaddicted.com/files/idgames2/hexen2/levels/a-c/buriedspire.zip"
  size: "855,693 bytes"
  sha256: "eb85ba1c74cedbcc84893d130b4085e6d3c073ef1fd95a7488051221a6769f25"
  mirrors:
    - {file: true, label: "Mirror: Gamers.org", url: "https://www.gamers.org/pub/idgames2/hexen2/levels/a-c/buriedspire.zip"}
    - {file: true, label: "Mirror: FU Berlin", url: "https://ftp.fu-berlin.de/pc/games/idgames2/hexen2/levels/a-c/buriedspire.zip"}
sources:
  - {label: "Readme at Quaddicted", url: "https://www.quaddicted.com/files/idgames2/hexen2/levels/a-c/buriedspire.txt"}
  - {label: "idgames2 archive listing", url: "https://www.quaddicted.com/files/idgames2/hexen2/levels/a-c/"}
---

Jeremy Statz finished this unused Portal of Praevus level after working on the
mission pack. It stands on its own, replaces no campaign map and has no
deathmatch starts.

## Install and play {#install-and-play}

1. Save your current game and quit. You need [retail Hexen II and Portal of Praevus](/play/get-the-game/#what-you-actually-need).
2. Find the `portals` folder containing `pak3.pak`. Create `maps` inside it if
   needed. Copy only `buriedspire.bsp` from the ZIP to
   `portals/maps/buriedspire.bsp`. If that file already exists, don't overwrite it.
3. To start as the Demoness, launch Hexenwail with
   `-portals +playerclass 5 +map buriedspire`. If you're already playing the
   expansion, save first, open the console with `~` and type `map buriedspire`.

**First encounter:** Walk straight down the torchlit hall between the two low
fireplaces. The double doors open as you approach. Step out of the centre of
the doorway: an archer has a clear shot down the hall.

To uninstall, quit and remove only the `buriedspire.bsp` you added. Keep it
if you want to resume a save on this map.

The readme is undated. The month listed here comes from the idgames2 archive.
