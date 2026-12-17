---
title: "Apocalypse Bots for Hexen II"
description: "Fill empty deathmatch slots with computer opponents. The first public alpha was tested on the five RAVDM maps."
authors: ["M. “Doomwolf” Hutchings"]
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

Start a listen server with `-listen -game apocbot`. The host can use `apoc_add` for one
opponent, `apoc_add_max` to fill the game or `apoc_kill_all` to clear the bots.

Bots do not follow you to the next level. Set `temp1` to the number that should join at
the start of each map. Item use is incomplete in this alpha.
