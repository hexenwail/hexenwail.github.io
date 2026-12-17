---
title: "Apocalypse Bots for Hexen II"
description: "Fill empty deathmatch slots with computer opponents. The first public alpha was tested on the five RAVDM maps."
authors: ["M. “Doomwolf” Hutchings"]
updated: "2026-12-17"
verified: "2026-12-17"
verifiedAgainst: "Linux: Hexenwail 0.8.1.6 failed at startup; development build with #989 loaded ravdm1, added and cleared bots, then started ravdm2"
released: "2002-04-08"
version: "0.2.0 alpha"
releaseType: "Mod"
engine: "Hexen II 1.11"
vanilla: true
needsPraevus: false
modes: ["Deathmatch"]
classes: []
tags: ["bots", "deathmatch"]
download:
  filename: "apocbot-0.2.0.tgz"
  primary: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexen2%20mods/apocbot-0.2.0.tgz/download"
  size: "382,823 bytes"
  sha256: "d09f80d409b2052832e517fb4b16a0fdfcce133bf6452064e9d65ffc90283615"
  mirrors:
    - {file: true, label: "Mirror: FreeBSD", url: "https://pkg.freebsd.org/ports-distfiles/uhexen2/apocbot-0.2.0.tgz"}
sources:
  - {label: "Archived apocbot/manual.txt", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/apocbot%2Fmanual.txt"}
  - {label: "Hammer of Thyrion downloads", url: "https://sourceforge.net/projects/uhexen2/files/HoT%20-%20Other%20content/hexen2%20mods/"}
  - {label: "Release history and tested maps", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/apocbot%2Fhtml%2Freleases.html"}
  - {label: "Project news, April 2002", url: "https://archive.org/download/h2_hexenworld_dot_org_mods/h2_hexenworld_dot_org_mods.zip/apocbot%2Fhtml%2Fprojnews.html"}
---

## Play offline on Linux

**Hexenwail 0.8.1.6 stops at statement 66895.** Use [CronosBot](/maps/cronosbot/#play-offline-on-linux)
on that release. For Apocalypse Bots, use a build with the
[gamecode loader fix](https://github.com/hexenwail/hexenwail/pull/989).
You don't need to patch the mod.

1. Unpack `apocbot-0.2.0.tgz` in a temporary folder. Beside your retail
   `data1/`, create `apocbot/` and copy the mod's `progs.dat` and
   `autoexec.cfg` into it. The second file defines the bot commands.
2. From the folder containing `data1/` and `apocbot/`, run the fixed
   executable with a separate profile. Replace `hexenwail` with its path
   if it isn't on your `PATH`:

   ```sh
   hexenwail -basedir "$PWD" -userdir "$PWD/apocbot-profile" \
     -noportals -noudp -game apocbot -listen 4 +deathmatch 1 +coop 0 +map ravdm1
   ```

3. In **Atrium of Immolation**, open the console with the key below
   **Esc**, enter `apoc_add` and close the console. Look for a name
   followed by **has entered the game**. If the command is unknown,
   `impulse 200` adds a bot without the config file.
4. `apoc_add_max` fills the remaining slots, for three opponents in this
   four-player match. `apoc_kill_all` leaves you alone in the arena.

Bots don't follow you between levels. To start the next arena with bots,
enter `temp1 2` and then `map ravdm2`. Set `temp1 0` before loading
another map to start alone.
