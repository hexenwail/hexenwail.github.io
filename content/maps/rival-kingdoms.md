---
title: "Rival Kingdoms"
description: "Two castles, two crowns. Both sides have to defend their throne room while trying to take the other team’s crown."
authors: ["Kain§ter", "Kor Skarn", "Dark Ravager"]
released: "1999-03-28"
version: "0.93 (game code)"
releaseType: "HexenWorld"
engine: "HexenWorld"
vanilla: false
needsPraevus: false
modes: ["Team play"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Succubus", "Dwarf", "Troll", "Femme Warrior"]
tags: ["hexenworld", "teamplay", "siege", "medieval"]
download:
  filename: "rivalkingdoms.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/rivalkingdoms.tgz/download"
  size: "12,026,172 bytes"
  sha256: "c87c8e4dba2aa410fbe37766303659081bd226932b2ecc9b754d4e481d92e1e2"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/rivalkingdoms.tgz"}
sources:
  - {label: "Archived rk/help/rkhelp.htm", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/rk%2Fhelp%2Frkhelp.htm"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/"}
  - {label: "Release and patch announcements (Wayback)", url: "https://web.archive.org/web/20010108092200/http://www.hexenworld.com/kingdoms/"}
  - {label: "Project credits (Wayback)", url: "https://web.archive.org/web/20001207043500/http://www.hexenworld.com/kingdoms/credits.htm"}
  - {label: "Rival Kingdoms FAQ (Wayback)", url: "https://web.archive.org/web/20001207052700/http://www.hexenworld.com/kingdoms/faq.htm"}
---

Unlike [Siege](/maps/siege/), neither team gets to concentrate on defence alone. Gold
and Blue have to find the key to the rival throne room and capture the crown. The Troll
and Femme Warrior join the six Siege classes.

## Install and join

1. Set up [HexenWorld](/play/multiplayer/#hexenworld) first. Find the folder
   containing your retail `data1/` and `hw/pak4.pak`.
2. Unpack `rivalkingdoms.tgz` in a temporary folder (`tar -xzf rivalkingdoms.tgz`).
   Copy the whole `rk/` folder **beside** `hw/`. Leave your `data1/` alone:
   the archive's `data1/rk.cfg` is for hosting. Ignore the three Windows
   installers described in `rk/rkinstall.txt`. They were for an older release.
3. Check for `rk/maps/rkmeso.bsp` and `rk/hwprogs.dat`. If you see
   `rk/rk/maps/`, move the inner `rk/` up one level.
4. Start your HexenWorld client as a player, not a spectator. Open the
   [DarkRavager Rival Kingdoms listing](/community/servers/#darkravager-rival-kingdoms).
   Open the console with the key below **Esc** and enter the command for
   your client, including the port.

## Start a round

In the start room, enter `impulse 251` in the console repeatedly until
**Next Player Class** shows the class you want. The change takes effect
on respawn. Before the match, use `kill` in the start room or barracks to
respawn as that class. Once play begins, wait for your next death.

Walk through the double doors to a teleporter: **gold** for Team 1,
**blue** for Team 2, or **red** in the middle for automatic assignment.
Once everyone has chosen sides, press the large wall button in your
barracks. The exits open and the clock starts when **both teams** have
pressed their buttons. See `rk/help/rkhelp.htm` for class abilities and
`rk/autoexec.cfg` for class shortcuts.

## Which release?

The date is for Kain§ter’s public beta announcement. This Hammer of Thyrion
package includes `rkmeso`, `rkrome`, `rkstrike` and `rktibet`. The welcome
message in `rk/hwprogs.dat` says **v0.93**. The sample server name in
`data1/rk.cfg` says **v.90**, and the public server advertises **v.93b**.
Those names don't establish that the server runs the same game code.
