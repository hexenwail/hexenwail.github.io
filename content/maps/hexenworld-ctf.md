---
title: "HexenWorld CTF"
description: "Capture the flag with two kinds of grappling hook and a raven’s-eye view before you join a team."
authors: ["Phoebus", "Kor Skarn", "Phayyde", "Ancient 1", "MadMax", "Tobey", "Headrot"]
released: "1999-10"
version: "0.92 beta"
releaseType: "HexenWorld"
engine: "HexenWorld 0.15"
vanilla: false
needsPraevus: false
modes: ["Capture the flag", "Team deathmatch", "Deathmatch"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Demoness"]
tags: ["hexenworld", "teamplay", "ctf", "grappling-hook"]
download:
  filename: "hwctf.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/hwctf.tgz/download"
  size: "9,171,004 bytes"
  sha256: "fdd42d88a2f9fbda1dc0c237251112d1be222801f4c4c71a64073af7b28a85b2"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/hwctf.tgz"}
sources:
  - {label: "Archived hwctf/readme.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/hwctf%2Freadme.txt"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/"}
  - {label: "HWCTF release announcement (Wayback)", url: "https://web.archive.org/web/19991018194453/http://hexenworld.com:80/hwctf/"}
---

Kor Skarn based HWCTF on Phayyde's [HexDev Hexen II CTF](/maps/hexdev-ctf/).
They use different servers and folders: `hwctf/` is for HexenWorld,
`h2ctf/` for regular Hexen II.

## Install and join

1. Set up [HexenWorld](/play/multiplayer/#hexenworld). Unpack
   [`hwctf.tgz`](/files/#hexenworld-ctf) in a temporary folder. The TGZ
   already contains `hwctf/`; skip the Windows installer described in
   `hwctf/readme.txt`.
2. Create `hwctf/` beside `data1/` and `hw/`. From the archive's `hwctf/`,
   copy `maps/`, `gfx/`, `models/`, `sound/` and `strings.txt` into it.
   Check for `hwctf/maps/hwctf_temple.bsp`.
3. Skip `config.cfg` and `autoexec.cfg` to keep your controls. Both copies
   of `hwctf.cfg` (in `data1/` and `hwctf/`) and `hwprogs.dat` are for
   hosting. Leave your `data1/` alone.
4. [Connect to the host](/play/multiplayer/#hexenworld) as a player.
   The raven is part of the mod, not the client's spectator setting.

## Start a round

As a raven, press **1** for Gold, **2** for Silver or **3** for the
smaller team (random if tied). If you've changed your weapon keys,
use `impulse 1`, `impulse 2` or `impulse 3` in the console. In a start
room such as `hwctf_start2`, walk through a team portal instead. The host
can force automatic assignment.

Carry the enemy flag back and touch **your own flag at home** to score.
If yours is missing, recover it first: touch your dropped flag to send
it straight home. `impulse 240` shows the scores. Servers can also run
team or free-for-all deathmatch without flags.

[Bind the grappling hook](/play/multiplayer/#grappling-hook). With the
default ThreeWave hook, hold the key to pull yourself to a wall and
release to drop. With the swing hook, release to hang and press again to
detach. Switch while detached with **`impulse 243`**, not `253` as the
readme's hook section suggests. `hwctf/autoexec.cfg` and the readme's
command list agree: **`impulse 253` drops the flag**.

## Which release?

The project announced **beta 0.92** in October 1999. The readme calls
for Hexen II 1.11 or 1.12 and HexenWorld 0.15. The TGZ has 11 maps.
The [hexenworld.org collection](/play/multiplayer/#hexenworld-mods) has
the same `hwprogs.dat` but 25 maps. If the host uses `towerctf`, for
example, you'll need the collection's `hwctf/` files.

Checked 2026-12-17 against both packages, map data, readme and
configuration files, not a live match.
