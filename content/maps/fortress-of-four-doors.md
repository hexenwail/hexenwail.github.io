---
title: "Fortress of Four Doors"
description: "A central fortress connects 17 single-player maps across all four worlds of Hexen II. Eidolon returns for the finale."
authors: ["C. Alan “calan” Larsen"]
released: "2006-04-30"
releaseType: "Hub"
engine: "Hexen II"
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []
tags: ["hub-based", "medieval", "egyptian"]
download:
  filename: "fo4d.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexen2%20mods/fo4d.tgz/download"
  size: "8,423,879 bytes"
  sha256: "15a8363dcf290f73acef0f6792899577be896af898c2f19030101b712b9b2cd7"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/fo4d.tgz"}
sources:
  - {label: "Archived fo4d/readme.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/fo4d%2Freadme.txt"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexen2%20mods/"}
---

## Install and play {#install-and-play}

Use the full Hexen II game, not the demo. You don't need *Portal of Praevus*.
Extract `fo4d.tgz` **beside** `data1`. The archive already contains `fo4d/`:
look for `fo4d/strings.txt` and `fo4d/maps/hexn1.bsp`. Keep all 17 maps together.

For the Paladin, run [Hexenwail](/play/installing-mods/#starting-the-first-level)
with `-noportals -game fo4d +playerclass 1 +map hexn1`. Press **Esc** if the
menu stays up.

1. Walk up to the table between the two flames. Jump onto it (**/** by
   default) and keep moving into the red horse banner. You'll pick up the
   **Vorpal Sword** and open a passage **behind** you.
2. Turn around, go through the raised door and follow the winding stairs
   down. Pick up the helmet on the way into the stone golem's room.
3. Defeat the golem to open the arch into the garden. Circle behind the
   stone shrine for the **Double Bladed Axe**. Come back to the carved
   figure on the front. Walk up to it, then crouch (**Space**) and move
   through the red portal.

You're still in the Fortress (`hexn1`). Follow the dark passage past the
supplies and break through the wall on the left near the far end to reach
the stables. Don't start `hexn2` from the console to continue.

Tested through the stables in Hexenwail 0.8.1.6 on Linux with retail Hexen II.
The campaign has no separate difficulty settings. A few maps are short
connecting pieces; Larsen singles out the last battle as particularly hard.

Larsen allows distribution with the unmodified readme and asks to be
contacted first for inclusion in mission packs, CDs or giveaways.

The date is for this Hammer of Thyrion package on SourceForge. The author’s readme does
not date the original release.
