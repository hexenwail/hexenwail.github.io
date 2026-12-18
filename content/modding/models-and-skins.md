---
title: "Models and skins"
description: "What a Hexen II .mdl holds and how it differs from Quake's: the two formats, model flags, palette translucency and skins. Then reskin the barrel and install it in a mod folder."
weight: 70
updated: "2026-12-18"
verified: "2026-12-18"
verifiedAgainst: "mdlskin.py with Python 3.13 and ImageMagick 7.1.2-36 on Linux x86-64, retail Hexen II 1.11 data. Reskinned barrel in the Hexenwail 0.8.1.8 Linux client (commit 89787db8e, GL under Xvfb), compared with an unmodded run from the same spot. All 475 retail models in pak0, pak1 and Portal of Praevus pak3 parsed; lossless round trips for barrel.mdl (IDPO) and yakman.mdl (RAPO). Format facts from that commit's engine/h2shared model loaders and common/genmodel.h. qME, QuArK and Quake 1 Model Viewer were not run."
authors: ["Editor"]
entities: ["obj_barrel", "obj_chest2"]
tags: ["assets", "models"]
---

A Hexen II model is one `.mdl` file. It holds the mesh, every animation
frame and the skins. The skins are 8-bit images in the game's 256-colour
palette, not separate image files. [Reskin the barrel](#reskin) to try it,
or read about the format first.

## Two formats {#formats}

| | Base game | Portal of Praevus |
| --- | --- | --- |
| Header | `IDPO`, version 6 | `RAPO`, version 50 |
| Layout | Same fields as a Quake model | One more header field, `num_st_verts` |
| Texture coordinates | One per vertex | A separate list; each triangle picks its own |
| Retail models | All 367 in `pak0.pak` and `pak1.pak` | 100 of the 108 in `pak3.pak` |

In a `RAPO` model one vertex can use different texture coordinates in
different triangles, so the skin layout isn't limited to Quake's
front-and-back halves. Hexenwail's loaders accept both formats in either
game. A tool written only for Quake models may not open `RAPO` files;
the [qME preview on our files page](/files/#qme) says it supports them.

Vertex positions are stored as bytes. A frame point is
`scale × byte + scale_origin` per axis, so the header's `scale` and
`scale_origin` set the model's size. The result is relative to the
entity's `origin`.

Hexenwail's GL loader stops with an error on a model over 2,000 vertices,
2,048 triangles, 256 frames or 32 skins, or a skin taller than 2,048
pixels. Its software renderer allows skins up to 480 pixels tall and
requires the width to be a multiple of 4. All retail skins meet both
limits. The tallest are 437 pixels, on models in `models/boss/`, and the
widest is `ph_eido.mdl` at 624.

## Model flags {#flags}

The `flags` header field is a bit mask. Bits 0 to 7 have the same names
as Quake's. Bits 8 to 23 are Hexen II's own. The ones mappers meet most:

| Bit | Value | Name | Effect | Retail models |
| --- | --- | --- | --- | --- |
| 3 | `8` | `EF_ROTATE` | Spins, like a pickup | 119 |
| 12 | `4096` | `EF_TRANSPARENT` | Index 0 is a hole; odd indices draw at `r_wateralpha` | 14 |
| 14 | `16384` | `EF_HOLEY` | Index 0 is a hole | 24 |
| 15 | `32768` | `EF_SPECIAL_TRANS` | Each index is a colour plus an opacity step | 4 |
| 16 | `65536` | `EF_FACE_VIEW` | Always turns to face the viewer | 5 |

Trail bits such as `EF_ROCKET` (`1`), `EF_GRENADE` (`2`), `EF_GIB`
(`4`), `EF_ICE` (`512`) and `EF_ACIDBALL` (`4194304`) emit particles
behind a moving model. The full list, with comments, is in
[`gl_model.h`](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/engine/h2shared/gl_model.h#L673-L700).
Counts are over all 475 retail `.mdl` files, including the mission
pack's replacements.

These flags belong to the model file, not to a map entity. The same
`barrel.mdl` behaves the same way wherever it's used.

## Palette, translucency and glow {#palette}

Every skin pixel is an index into `gfx/palette.lmp`, 256 RGB colours.
On an ordinary model every index is drawn solid. The three translucency
flags above give some indices a meaning beyond their colour:

- **`EF_HOLEY`:** index 0 is see-through, the rest are solid.
- **`EF_TRANSPARENT`:** index 0 is see-through. Odd indices are translucent
  at the `r_wateralpha` setting; even ones are solid.
- **`EF_SPECIAL_TRANS`:** the high four bits choose one of 16 colours and
  the low four bits an opacity step. The palette colour at that index
  isn't shown.

So on these models, two pixels of the same colour can behave differently.
A converter that matches colours can't tell them apart. Edit those skins
in an editor that keeps the palette indices.

Unlike Quake, Hexen II has no glowing (fullbright) skin colours. Quake
lights palette indices 224–255 at full brightness. Raven's
`gfx/colormap.lmp` marks only index 255, which is also the palette's
transparent entry, so nothing on a Hexen II skin glows.
[The engine source explains the measurement.](https://github.com/hexenwail/hexenwail/blob/89787db8ec8b456d864c3bf48d68045e14133d6a/engine/h2shared/gl_vidsdl.c#L3636-L3662)

## Skins and skin groups {#skins}

Hexenwail accepts up to 32 skins per model, all the same size. A map entity's
`skin` key picks one, counting from 0. The [chest skin exercise](/modding/getting-set-up/#model-skins)
switches [`obj_chest2`](/reference/obj_chest2/) between its three skins.
A number past the last skin draws skin 0. In developer mode Hexenwail
reports it.

Skins 100 and 101 are special. They draw `gfx/skin100.lmp` (stone) and
`gfx/skin101.lmp` (ice) over any model. The game code uses them for
petrified and frozen victims.

A skin can also be a **group** of images that animates on its own, as in
Quake. No retail model uses one. Hexenwail's GL renderer shows at most
four images of a group, at 10 a second, and ignores the stored timing.

## Editing tools {#tools}

[Our files page](/files/) lists three Windows tools that open `.mdl`
files. We have not run them for this guide.

- [Quake Model Editor (qME) 3.1 preview 2 Lite](/files/#qme): edit the
  mesh, frames and skins. Its listing says it supports the mission-pack
  format. Keep its own `.mdo` file as your master copy, because exporting
  to `.mdl` drops some editor data.
- [QuArK](/files/#quark): a model viewer with skin editing, besides its
  map and texture tools.
- [Quake 1 Model Viewer](/files/#q1mv): inspect animation frames.

For skins alone you don't need a model editor. [`mdlskin.py`](/modding/models-and-skins/mdlskin.py)
is a short Python script written for this guide. It exports a skin as a
PNG that any image editor opens, and writes your edited PNG back into a
copy of the model in the Hexen II palette. It needs only Python 3 and
handles both formats.

## Reskin the barrel {#reskin}

Turn the brown barrels in Blackmarsh purple, without touching the game's
files. You need the **retail** game: Hexenwail refuses mod folders with
the demo data. The steps were tested on Linux; on Windows, use `py` or
`python` and your own paths.

1. Make an empty working folder and save [`mdlskin.py`](/modding/models-and-skins/mdlskin.py)
   there. Copy the palette and the model out of your own `pak0.pak`.
   Change `~/hexen2` to your installation folder:

   ```sh
   python3 mdlskin.py extract ~/hexen2/data1/pak0.pak gfx/palette.lmp palette.lmp
   python3 mdlskin.py extract ~/hexen2/data1/pak0.pak models/barrel.mdl barrel.mdl
   python3 mdlskin.py info barrel.mdl
   ```

   The last command should print `IDPO v6, flags 0x0 (none)` and
   `skins: 3 at 132x96`: an ordinary model with three skins.
2. Export the first skin:

   ```sh
   python3 mdlskin.py export barrel.mdl 0 palette.lmp barrel_0.png
   ```

3. Open `barrel_0.png` in any image editor. Recolour the wood, keep the
   size at 132 × 96, and save it as `edited.png`. Paint over the existing
   layout: it is unwrapped onto the mesh, so moving a part moves where it
   lands. To get the result shown here without an editor, use ImageMagick:

   ```sh
   magick barrel_0.png -modulate 100,100,25 PNG24:edited.png
   ```

4. Put your image into a copy of the model:

   ```sh
   python3 mdlskin.py import barrel.mdl 0 palette.lmp edited.png barrel_new.mdl
   ```

   It reports how many palette colours it used: 46 for the ImageMagick
   version. Each pixel gets the nearest palette colour, never index 0 or
   255, so the result can't become see-through on a model that uses the
   translucency flags. An indexed PNG that still has the Hexen II palette,
   such as an unedited export, keeps its indices exactly.
5. Install it as a mod. Beside `data1`, make `purple/models/` and copy
   `barrel_new.mdl` there as `barrel.mdl`:

   ```sh
   mkdir -p ~/hexen2/purple/models
   cp barrel_new.mdl ~/hexen2/purple/models/barrel.mdl
   ```

6. Launch Hexenwail with `-game purple -noportals +map demo1`. Open the
   console and enter `god`, `notarget`, `noclip` and
   `setpos -2423 -480 -100 20 90 0`. Close the console. You're looking
   at two purple barrels on a stone floor. Without `-game purple`, the
   same spot shows two brown ones.

The other two skins are unchanged. To undo, delete the `purple` folder.

**From a PCX.** The import step reads PNG only. Convert a PCX first, for
example with `magick skin.pcx skin.png`. We exported the barrel skin,
converted it to PCX and back with ImageMagick, and imported the result.
Every pixel kept its colour. The only change was that pure black moved
from index 0 to index 1, which is the same black on the screen.

**Translucent models.** On an `EF_TRANSPARENT` or `EF_SPECIAL_TRANS`
model, `import` refuses a converted PNG. Choosing by colour would change
which pixels are translucent. It accepts an indexed PNG that still uses
the Hexen II palette, so use an editor that preserves the palette.

## Common problems {#problems}

- **`is 120x96; the model's skins are 132x96`:** the image size changed.
  Changing the skin size would also mean moving every texture coordinate
  in the mesh, which needs a model editor.
- **The game shows the old barrel:** the mod folder must be beside
  `data1`, the file must be `models/barrel.mdl` inside it, and you must
  launch with `-game` and that folder's name.
- **A mission-pack model looks wrong in a Quake tool:** it is probably
  a `RAPO` model. Run `mdlskin.py info` to check the format.
