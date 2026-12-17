---
title: "CronosBot for Hexen II"
description: "Deathmatch bots with a choice of class and their own priorities for picking targets and using artifacts."
authors: ["Cronos"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Hexenwail 0.8.1.6 on Linux: hcbots-1.0.4.tgz checksum, offline play on ravdm1, bot removal and return to Blackmarsh"
released: "1999-12-31"
version: "1.04"
releaseType: "Mod"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Deathmatch"]
classes: []
tags: ["bots", "deathmatch"]
download:
  filename: "hcbots-1.0.4.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexen2%20mods/hcbots-1.0.4.tgz/download"
  size: "457,545 bytes"
  sha256: "9ff0bca1837851f497588ffaac9b9b34c279953d9d7a01f61cb2650cc4a36eaf"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/hcbots-1.0.4.tgz"}
sources:
  - {label: "Archived hcbots/cronosbot.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/hcbots%2Fcronosbot.txt"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexen2%20mods/"}
  - {label: "Quick start and boss maps", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/hcbots%2Freadme_old.txt"}
---

## Play offline on Linux

Use the [Hexenwail Linux ZIP](/play/engines/#where-the-files-go) and
retail Hexen II. You don't need HexenWorld or a separate server.

1. Unpack `hcbots-1.0.4.tgz` in a temporary folder. Beside `data1/`,
   create a **new** `hcbots/` folder and copy **only** `hcbots/progs.dat`
   into it. Leave `data1/` and both of the mod's `.cfg` files alone.
   The manual's F12 and F8 shortcuts depend on those old bindings.
2. Open a terminal in the folder containing `data1/`, `hcbots/` and
   `linux-x86_64/`. Use a fresh `hcbots-profile` for separate settings:

   ```sh
   ./linux-x86_64/bin/hexenwail -basedir "$PWD" -userdir "$PWD/hcbots-profile" \
     -noportals -noudp -game hcbots -listen 4 +deathmatch 1 +coop 0 +map ravdm1
   ```

   `-listen 4` gives you and up to three bots room to play. `-noudp`
   keeps the match local. If you see `couldn't load strings.txt`, check
   that your retail copy has `data1/strings.txt` in lowercase.
3. In **Atrium of Immolation**, look for `Now playing the Hexen2 CronosBots v1.04`.
   Open the console with the key below **Esc**, enter `impulse 151` and
   close it. Give the bot a few seconds to join. Hold **Q** to see both
   names in **Rankings**. `Unknown command "qweflop"` is harmless with
   the mod's `autoexec.cfg` left out.
4. Repeat `impulse 151` for another opponent. `impulse 154` clears the
   arena and prints `All bots removed`.

**Back to single-player:** enter `quit`, then start Hexenwail normally
without the match arguments. Don't start a campaign with CronosBot loaded:
the package's `README.linux` warns that changing levels can crash the game.
You can remove `hcbots/` and `hcbots-profile/` after quitting.

Cronos released the 1.04 source on 31 December 1999. The Hammer of Thyrion
package linked here includes compiled game code, not just source.
