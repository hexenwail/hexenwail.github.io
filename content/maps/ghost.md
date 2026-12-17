---
title: "Ghost"
description: "A HexenWorld deathmatch variant with a chase camera, alternate weapon respawns and a twist on Hoard the Icon."
authors: ["Phoenikz"]
released: "1999-07-16"
version: "1.2"
releaseType: "HexenWorld"
engine: "HexenWorld"
vanilla: false
needsPraevus: false
modes: ["Deathmatch"]
classes: ["Paladin", "Crusader", "Necromancer", "Assassin", "Demoness"]
tags: ["hexenworld", "spectator", "grappling-hook"]
download:
  filename: "ghost12.zip"
  primary: "https://ftp.idtech.space/fileplanet/planetquake/hexenworld/phoenikz/ghost12.zip"
  size: "407,747 bytes"
  sha256: "4adf4a17745bbb5d92301470bac65996dc7ddde28eb5156cde088ba464e4d984"
sources:
  - {label: "The Phoenikz Project, dated download listing (Wayback)", url: "https://web.archive.org/web/19991003121932/http://www.hexenworld.com/nikz/"}
  - {label: "Ghost rules and server settings (Wayback)", url: "https://web.archive.org/web/19991105104803/http://www.hexenworld.com/nikz/ghost.html"}
---

The server selects Ghost with `dmmode 1`. For a view from the sidelines, use `impulse
128` to spectate, then `impulse 130` to follow a player. Repeating the second command
changes who you follow. Returning to play resets your frag count.

This ZIP is the server package. Put the files in `ghost/` and start the server with
`-game ghost`. The example configuration uses a public remote console password. Replace
it before hosting. The separate hook sounds and key bindings described by Phoenikz are
not in this ZIP.
