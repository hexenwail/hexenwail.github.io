---
title: "Downloads"
description: "Download Hexen II engines, tools, maps, mods and patches. Check your file against its size and SHA-256 before installing."
---

[Search by filename or checksum](/search/) across Downloads and Maps & Mods.
Without JavaScript, use **Find** in the [checksum list](/files/sha256sums.txt).

## Check a download {#checksums}

Check the file **before unpacking**. Open a terminal in the download
folder and substitute the name of your file, keeping the quotes:

- **Windows PowerShell:** `Get-FileHash -LiteralPath 'filename.zip' -Algorithm SHA256`
- **macOS:** `shasum -a 256 'filename.dmg'`
- **Linux:** `sha256sum 'filename.tgz'`

Compare all 64 digits with the SHA-256 for your version and platform.
Uppercase and lowercase letters mean the same thing. If they differ,
don't open the file.

**Several Linux downloads?** Save [sha256sums.txt](/files/sha256sums.txt)
beside them and run `sha256sum --ignore-missing -c sha256sums.txt` there.
The list covers this page and direct downloads from [Maps & Mods](/maps/).
Each filename gets one line. If a verified copy uses a different name,
both appear: `qme31.zip` and `qme31_p2.zip` have the same checksum.

Look for **your filename** followed by `OK`. A renamed file such as
`siege (1).tgz` won't be checked by that command. Check it separately
with `sha256sum 'siege (1).tgz'`. If you see `FAILED`, check the version
and try another copy before running or extracting anything.

If **Download** fails, try a **Mirror** for the same file on an independent
host. An **Alternate** is another copy from the same provider. Both should
match the byte count and checksum shown here. Release pages, project sites
and checksum lists are references, not mirrors.

## Choosing a map or pack {#choosing-a-map-pack}

For [a single map](/play/installing-mods/#a-single-map), try
[The Temple of Chaos](#temple-of-chaos) for solo or co-op play, or
[Buried Spire](#buried-spire) for a solo outing with Portal of Praevus.
[Ominous Inaugural](#ominous-inaugural) is a deathmatch arena for two to four.

For a short single-player quest, try [Ahumado’s Skull](#ahumados-skull).
For a full campaign, start [Fortress of Four Doors](#fortress-of-four-doors).
For a five-arena deathmatch rotation, get [DM Pak](#dm-pak).
Browse [Maps & Mods](/maps/) for more levels and collections.

## Which mod do I need?

**Single-player:** plant a [Magic Acorn](#magic-acorn), throw
[the Eye of Ra](#eye-of-ra) or shrink yourself with
[the Orb of the Meek](#orb-of-the-meek). [Extra Abilities](#extra-abilities)
gives each class a new skill, like trading health for mana as a Necromancer.
For a different weapon, choose your class:

- **Paladin:** spend blue mana on impact with [Super Gauntlets](#super-gauntlets).
- **Crusader:** spend EXP to throw the Warhammer with [Weapon Leech](#weapon-leech).
- **Assassin:** fire sheep instead of bolts with [Deadly Sheep](#deadly-sheep).
- **Necromancer:** try [SuperNecro](#supernecro) for rapid fire or
  [Lightning Sorcery](#lightning-sorcery) for a new spell.

**Which spider mod?** [Spiders!](#spiders) (`bigspdrs.zip`) makes the small
spiders bigger. [Arachnophobia](#arachnophobia) (`spiders.zip`) lets you
summon a follower.

**Other monsters:** [Red Medusa](#red-medusa) replaces the green Medusa
with a weaker red one. [Ovinomancer Imp](#ovinomancer-imp) lets the Imp Lord
from a Summoning Stone turn enemies into sheep.

Each supplies its own `progs.dat`. Keep them in separate folders and load
one at a time. [Still firing ordinary bolts?](/play/installing-mods/#weapon-mods)

**HexenWorld:** ask your host which version to use. The [standalone mods](#mods) are smaller
than the [hexenworld.org collection](#hexenworld-mods), but some servers
use extra maps from that ZIP. See [which files to extract](/play/multiplayer/#hexenworld-mods).
