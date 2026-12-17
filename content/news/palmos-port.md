---
title: "PalmOS port"
date: 2006-07-15
tags: ["ports"]
description: "Henk Jonas has ported the engine to PalmOS."
---

Henk Jonas's Palm OS port is called **ZHexen 2**. Look for the **2**:
the similarly named ZHexen plays the first game.

### Installing the archived version

1. Get [ZHexen 2 version 1.5 from PalmDB](https://palmdb.net/app/zhexen-2).
   Unpack `zhexen2-1-5.zip` on your computer.
2. Sync `zhexen2.prc` to the device. Copy the **folder** `ZHexen2`
   into `PALM/Programs/` on an external SD card.
3. Open the `data1` folder **already in** `ZHexen2`. For the full game,
   copy in `pak0.pak` and `pak1.pak` from your Hexen II installation.
   Keep the supplied configuration files.

The first PAK should now be at `PALM/Programs/ZHexen2/data1/pak0.pak`,
not inside a second `data1` folder. The ZIP contains configuration and
save files but no PAKs.
