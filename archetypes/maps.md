---
title: "{{ replace .Name "-" " " | title }}"
description: ""
authors: []                      # required, e.g. ["River", "Ash"]
released: "{{ now.Format "2006-01-02" }}"           # original release date, not upload date
# Optional playtest: use both fields or neither. Report failures and limits too.
# verified: "YYYY-MM-DD"
# verifiedAgainst: "Engine version, OS, level and what worked or failed"
version: ""                      # release version, if known
releaseType: "Single map"        # Single map / Hub / Episode / Mod / Total conversion / DM
engine: "Any (vanilla-compatible)" # include the minimum version if required
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []                      # empty = all four
tags: []
screenshots: []                  # paths relative to static/, see /contribute/
download:                        # for a lost release, remove this block and fill in sources
  filename: ""
  primary: ""                    # required download URL
  # file: false                  # uncomment if primary opens a page instead of a file
  size: ""                       # required for direct files, e.g. "359,696 bytes"
  sha256: ""                     # required for direct files
  mirrors: []                    # e.g. [{label: "Mirror: Internet Archive", url: "…", file: true}]
sources: []                      # e.g. [{label: "Release thread", url: "…"}]
# Include the author's verbatim readme only with permission to republish it.
readme: ""
---
