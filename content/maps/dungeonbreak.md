---
title: "DungeonBreak"
description: "A team wins the round by locking every opponent in a dungeon. Most prisoners need a teammate to get them out."
authors: ["Desperado", "Phoenikz", "Tru ICEDUDE"]
released: "1999-05-30"
releaseType: "HexenWorld"
engine: "HexenWorld"
vanilla: false
needsPraevus: false
modes: ["Team deathmatch"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Demoness"]
tags: ["teamplay", "hexenworld", "grappling-hook"]
download:
  filename: "dungeonbreak.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/dungeonbreak.tgz/download"
  size: "5,387,367 bytes"
  sha256: "dc4145cc21b0bdbbb6e206cf6b50e5aaa57633522ff79b8e959e08457c1fc384"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/dungeonbreak.tgz"}
sources:
  - {label: "Archived db/readme.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/db%2Freadme.txt"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/"}
---

## Install and join

1. Set up [HexenWorld](/play/multiplayer/#hexenworld). Unpack
   [`dungeonbreak.tgz`](/files/#dungeonbreak) in a temporary folder.
   Create `db/` beside `data1/` and `hw/`.
2. From the archive's `db/`, copy `maps/`, `gfx/`, `models/`, `sound/`,
   **`midi/`** and `strings.txt` into your `db/`. Check for
   `db/maps/castle.bsp`, not `db/db/maps/castle.bsp`.
3. Leave out `hexen.rc` and the `.cfg` files to keep your controls.
   `hwprogs.dat` and `server.cfg` are for hosting. If you host, make
   your own configuration; never reuse the supplied remote console password.
4. [Connect to the host](/play/multiplayer/#hexenworld) as a player,
   not a spectator. Ask for `castle` to learn the hookshot.

## Start a round

On `castle`, face the two team portals. Walk through the **left** one
for Silver (Moon), the **right** one for Gold (Sun), or step onto the
skull pad between them for a random team.

Death puts you in the enemy dungeon. To free teammates on `castle`,
press the button marked with the **enemy** emblem in their castle:
Gold players look for the silver moon, Silver players for the gold sun.
Be ready to run through the open door. Trap the entire opposing team
to win the round. On `canyon`, prisoners can also escape without help.

You start with a hook on `castle`. On `tunnel`, look underwater for one;
`egypt` has none. [Bind the hookshot](/play/multiplayer/#grappling-hook)
before using it. With the swing hook, hold the key to reel in, release
to hang and press again to detach. While hanging, jump to climb or crouch
to descend. Use `impulse 243` while detached to switch to a straight pull.

## Which release?

The date comes from `db/readme.txt`. The [hexenworld.org collection](/play/multiplayer/#hexenworld-mods)
has the same seven maps and `hwprogs.dat`, but a different `db/hook.cfg`:
the TGZ uses **U** to change hooks, the collection uses **Alt**. Neither
shortcut is installed by the steps above.

Checked 2026-12-17 against both packages, the Castle map, readme and
configuration files, not a live match.
