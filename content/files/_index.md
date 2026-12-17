---
title: "Downloads"
description: "Engines, tools, source code, mods, map packs and patches with SHA-256 checksums and source links."
---

[Search by filename or checksum](/search/), or use **Find** in your browser on this page.

## Check a download {#checksums}

Check the archive **before unpacking**. In PowerShell, run
`Get-FileHash .\filename.zip` with your file's name. Compare the SHA-256
with the entry for your exact version and platform.

On Linux, save [sha256sums.txt](/files/sha256sums.txt) beside your
downloads and run `sha256sum --ignore-missing -c sha256sums.txt` there.
The list covers this page and direct downloads from [Maps & Mods](/maps/).
Each filename gets one line. If a verified copy uses a different name,
both appear: `qme31.zip` and `qme31_p2.zip` have the same checksum.

Look for **your filename** followed by `OK`. A renamed file such as
`siege (1).tgz` won't be checked. If you see `FAILED`, don't run or
extract that download. Check the version and try another copy.

If **Download** fails, try a **Mirror** for the same file on an independent
host. An **Alternate** is another copy from the same provider. Both should
match the byte count and checksum shown here. Release pages, project sites
and checksum lists are references, not mirrors.

## Choosing a map pack

For a short single-player quest, try [Ahumado’s Skull](#ahumados-skull).
For a full campaign, start [Fortress of Four Doors](#fortress-of-four-doors).
Hosting deathmatch? [DM Pak](#dm-pak) has five arenas. For single levels
and packs inside larger collections, browse [Maps & Mods](/maps/).

## Which mod do I need?

Ask your host which version to use. The [standalone mods](#mods) are smaller
than the [hexenworld.org collection](#hexenworld-mods), but some servers
use extra maps from that ZIP. See [which files to extract](/play/multiplayer/#hexenworld-mods).
