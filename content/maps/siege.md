---
title: "Siege"
description: "Break into a castle and steal its crown, or keep the attackers out until the clock runs down."
authors: ["Michael Gummelt", "Perfecto Cuervo", "Josh Weier", "Jeremy Statz", "Mark Morgan", "Nathan Albury"]
released: "1998"
releaseType: "HexenWorld"
engine: "HexenWorld"
vanilla: false
needsPraevus: false
modes: ["Siege"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Succubus", "Dwarf"]
tags: ["hexenworld", "teamplay", "siege", "medieval"]
download:
  filename: "siege.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/siege.tgz/download"
  size: "8,616,438 bytes"
  sha256: "00e0fe0cc41ed26c2af230f3cfb36d38a577fffc42436a597703827f9548c004"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/siege.tgz"}
sources:
  - {label: "Archived siege/siege.htm", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/siege%2Fsiege.htm"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexenworld%20mods/"}
  - {label: "Siege news, including December 1998 updates (Wayback)", url: "https://web.archive.org/web/19990222120429/http://hexenworld.com:80/siege/main.html"}
  - {label: "Hammer of Thyrion 1.5.9: HexenWorld class selection", url: "https://github.com/sezero/uhexen2/blob/uhexen2-1.5.9/engine/hexenworld/client/menu.c#L2407-L2428"}
---

The attackers need the throne room key. They can use a catapult to batter the walls or
launch a player over them. The defenders can use the Icon of the Defender to send an
attacker to prison. The Dwarf trades speed and reach for armour and demolition skills.

## Install and join

1. Set up [HexenWorld](/play/multiplayer/#hexenworld) first. Find the folder
   containing your retail `data1/` and `hw/pak4.pak`.
2. Unpack `siege.tgz` in a temporary folder (`tar -xzf siege.tgz`). Copy the
   whole `siege/` folder **beside** `hw/`. Keep your existing `data1/`:
   the archive's `data1/siege.cfg` is for hosting, not joining.
3. Check for `siege/maps/siege.bsp` and `siege/hwprogs.dat`. If you see
   `siege/siege/maps/`, move the inner `siege/` up one level.
4. In [Hammer of Thyrion’s HexenWorld client](/play/multiplayer/#hammer-of-thyrion),
   choose **Multiplayer → Setup**, set **Spectator** to **No**, pick a
   **Current Class** and select **Accept Changes**. Try Paladin for a first
   game. The menu only offers Dwarf once Siege is loaded and skips the
   Succubus slot without Portal of Praevus.
5. Open the [DarkRavagerSiege listing](/community/servers/#darkravager-siege).
   Open the console with the key below **Esc** and enter the command for
   your client, including the port.

## Start a round

On `siege`, walk through the **left red ballista** to defend or the
**right blue catapult** to attack. When everyone has chosen sides, press
the ready button in your base. **Both teams** must press theirs before
the exits open and the clock starts. See `siege/siege.htm` for weapons,
climbing and catapult controls.

## Which release?

The welcome message in `siege/hwprogs.dat` identifies **Siege v0.02**.
The Hammer of Thyrion download contains `siege`, `besiege2`, `gorge` and `cryptsg`. The
year refers to the original mod. Hammer of Thyrion published this package in February
2005.

The [hexenworld.org collection](https://archive.org/details/h2_hexenworld_dot_org_mods)
also has a `siege/` folder. It contains the same guide but ten maps and a different
`hwprogs.dat`. The size and checksum here identify the four-map `siege.tgz`, not that
collection.
