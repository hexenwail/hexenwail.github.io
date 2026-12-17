---
title: "HexArena"
description: "Two players fight while the rest watch and queue for a turn. The winner stays for the next duel."
authors: ["Christian", "BludBath", "Desperado", "Dark Ravager", "Twisted", "Utopia", "Tominator"]
released: "1999"
version: "Beta 2"
releaseType: "HexenWorld"
engine: "HexenWorld"
vanilla: false
needsPraevus: false
modes: ["Deathmatch"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Demoness"]
tags: ["hexenworld", "duel", "spectator"]
download:
  filename: "ha2.zip"
  primary: "https://ftp.idtech.space/fileplanet/planetquake/hexenworld/hexarena/ha2.zip"
  size: "4,395,935 bytes"
  sha256: "9cb218acc134edf7b6fe1a0e2381726ed6af68eabc620043c8340427e62c6c3c"
sources:
  - {label: "Archived hexarena/hexarena.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/hexarena%2Fhexarena.txt"}
  - {label: "HexArena staff (Wayback)", url: "https://web.archive.org/web/19991011184447/http://hexenworld.com/hexarena/staff.html"}
  - {label: "HexenWorld downloads, October 1999 (Wayback)", url: "https://web.archive.org/web/19991012063211/http://hexenworld.com/"}
---

## Install and join

1. Set up [HexenWorld](/play/multiplayer/#hexenworld). Unpack `ha2.zip`
   or [`hexarena.tgz`](/files/#hexarena) in a temporary folder. The TGZ
   already uses lowercase filenames, so skip step 3 if you use it.
   Create `hexarena/` beside `data1/` and `hw/`.
2. From the archive's `hexarena/`, copy `maps/`, `gfx/`, `models/`, `sound/`
   and `strings.txt` into that folder. Check for `hexarena/maps/ksha1.bsp`.
   Skip `config.cfg` to keep your controls. The server uses `hwprogs.dat`
   and the sample `data1/hexarena.cfg`; don't overwrite your `data1/`.
3. On a case-sensitive filesystem such as Linux's, lowercase six filenames
   in your copy to match the [hexenworld.org collection](/play/multiplayer/#hexenworld-mods):
   `maps/Towers.bsp`, `gfx/SKIN102.LMP`, `sound/ha/CrowdCheer.wav` and
   the `.MDL` extensions on `forest_light1`, `forest_light2` and `ks_torch2`
   in `models/`. The map rotation calls for `towers`, not `Towers`.
4. [Connect to the host](/play/multiplayer/#hexenworld) as a **player**.
   The mod puts waiting players in the gallery, so don't choose the
   client's spectator mode.

## Start a round

In the gallery, **Health** shows your place in line. **1** means you're
next. Green Mana shows the champion's health and Blue Mana the challenger's.
Open the console with the key below **Esc**:

- `impulse 21` reports your position. `impulse 27` lists wins and losses.
- `impulse 20` steps out of line. Use it again **within five minutes**
  to rejoin at the back, or the server disconnects you.

When your turn comes, you're teleported into the arena with all weapons
and 200 health. Wait for **FIGHT!** before firing or using an artifact.
If the host enables `tomemode 1`, press the number of the weapon you're
holding to switch its Tome of Power effect on or off.

## Which release?

The 1999 date comes from HexenWorld's October listing. `ha2.zip` identifies
itself as **beta 2** in `hexarena/hwprogs.dat`. The TGZ and the collection
include `hexarena/hexarena.txt`, missing from `ha2.zip`. All three have
the same game code and 18 maps, apart from filename case.

Checked 2026-12-17 against the archives, game messages and guide,
not a live match.
