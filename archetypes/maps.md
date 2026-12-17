---
title: "{{ replace .Name "-" " " | title }}"
description: ""
authors: [""]
released: "{{ now.Format "2006-01-02" }}"
version: ""                      # release version, if known
releaseType: "Single map"        # Single map / Hub / Episode / Mod / Total conversion / DM
engine: "Any (vanilla-compatible)" # include the minimum version if required
vanilla: true
needsPraevus: false
modes: ["Single-player"]
classes: []                      # empty = all four
tags: []
screenshots: []                  # paths relative to static/, see /contribute/
download:
  filename: ""
  primary: ""
  size: ""
  sha256: ""
  mirrors: []                    # e.g. [{label: "Internet Archive", url: "…"}]
sources: []                      # e.g. [{label: "Release thread", url: "…"}]
# Include the author's verbatim readme only with permission to republish it.
readme: ""
---
