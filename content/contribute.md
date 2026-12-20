---
title: "Contribute"
description: "Test a Hexenwail build, choose a first engine issue or help with this site — with or without git."
---

## Help with the engine

Use the [development dashboard](/development/) to
[test a nightly or pull request](/development/#builds),
[report a bug](/development/#report) or
[choose a first contribution](/development/#contribute).
The instructions below are for **this website**.

## Fix a page in your browser {#browser}

At the bottom of the page you want to fix, choose **Suggest a correction**
to send us a note on GitHub. The form includes the page address. No GitHub
account? Send the address and your suggested wording on [Discord](/community/).

To propose the exact wording yourself, sign in to GitHub:

1. Choose **Edit this page on GitHub**. If GitHub asks you to fork the
   repository, accept. This gives you a copy to edit.
2. Change the text and select **Preview** to check the formatting. For
   example, `[Brian Raffel](URL)` makes his name a link. Change the words
   after the closing parenthesis to update the interview summary.
3. Select **Commit changes**, describe the fix, then **Propose changes**.
   Choose **Create pull request** and submit it for review. The site updates
   after we merge and publish the change.

**View page source** opens the current file on `main`. The old GitHub
repository `hexenwail/blog` was deleted. To repair a bookmarked GitHub file
link, replace `hexenwail/blog` with `hexenwail/hexenwail.github.io` and
keep the rest of the path. For example, here’s the
[current Interviews file](https://github.com/hexenwail/hexenwail.github.io/blob/main/content/archive/interviews.md).
Old **website** links under `/blog/` still redirect.

On [entity reference pages](/reference/), the source is a YAML file.
Edit the short description under `summary` or the article under `body`,
keeping the indentation. For a change to several pages, send a correction
instead and list the pages affected.

GitHub’s preview won’t show the site’s layout. If the text you want is
missing or there’s no edit link, use **Suggest a correction**.

## If you do not use git

Send a message on [Discord](/community/) or
[use the website submission form](https://github.com/hexenwail/hexenwail.github.io/issues/new?template=site.yml).
We can do the git part. Include the name you want credited and:

- **Correction:** the page URL, what should change and your source.
- **Map or mod:** the title, author, release date, engine requirements and a download
  link. For a lost release, send a link to the announcement instead.
  If you tried it, include [what you tested](#playtest).
- **[Screenshot](#screenshot):** the JPEG, map name, a description of the scene,
  credit and [permission to publish](#licensing).
- **News:** what happened, when, and a link to the announcement.
- **Tutorial:** the steps, the game and tool versions you tested, and when you tested them.
- **Public server:** the [listing and join details](/community/servers/#submit-server).

## Try a guide for the first time {#reader-test}

No writing experience needed. If you've never mapped for Hexen II, try
[building your first room](/modding/getting-set-up/) and moving the light.
If you're installing on a clean PC, try the [Windows](/play/engines/#windows-demo)
or [Linux](/play/engines/#linux) demo instructions through entering Blackmarsh.

[Tell us how far you got](https://github.com/hexenwail/hexenwail.github.io/issues/new?template=site.yml).
Include your operating system, tool versions, the last step that worked and
any help you needed beyond the page. If you got stuck, quote the instruction
and the error. Remove private paths and account details; don't send game files.

## If you do use git

Fork [the site repository](https://github.com/hexenwail/hexenwail.github.io/fork)
and clone your fork. In the `hexenwail.github.io` directory, choose **one**
command and replace the example filename with a short, lowercase name:

```sh
hugo new content news/my-release.md        # a news post
hugo new content maps/my-map.md            # a map or mod for the database
hugo new content modding/my-tutorial.md    # a tutorial
```

Edit the new file under `content/`. Fill in the fields between the `---` lines
and write the page below them. Run `make serve` and open
`http://localhost:1313/` to preview. Stop the server with Ctrl+C, then run
`make check` to build the site and check links and data. Push your changes to
your fork and open a pull request against `main`.
[CONTRIBUTING.md](https://github.com/hexenwail/hexenwail.github.io/blob/main/CONTRIBUTING.md)
lists the tools you need and how we review submissions.

## Adding a release to the database

One Markdown file in `content/maps/` plus any screenshots. The YAML between
the `---` lines generates the facts, search results and index groups. Put your
description and installation notes after the second `---`. For example:

```yaml
title:        "Your Map"
description:  "A flooded keep with a hidden exit."
authors:      ["You"]
released:     "2026-08-13"
version:      "1.0"
releaseType:  "Single map"       # or Hub / Episode / Mod / Total conversion / DM
engine:       "Any (vanilla-compatible)"
vanilla:      true
needsPraevus: false
modes:        ["Single-player"]
classes:      []                 # all four; otherwise list the playable classes
tags:         ["puzzle", "medieval"]
sources:
  - {label: "Release announcement", url: "https://..."}
screenshots:
  - file: "images/your-map/entrance.jpg"
    alt: "A drawbridge crosses the water to a portcullis."
    caption: "The entrance to the keep, by You."
download:
  filename: "yourmap-1.0.zip"
  primary:  "https://..."
  size:     "12,582,912 bytes"
  sha256:   "..."
  mirrors:
    - {label: "Mirror: Internet Archive", url: "https://...", file: true}
```

List at least one name in `authors`, with no blank entries. Include the
minimum engine version in `engine` if one is required. Replace today's date
in `released` with the original release date, not the archive upload date.
A year alone is fine if that is all you can verify. Omit `version` if unknown.

List each supported [play mode](/maps/#by-mode) in `modes`, for example
`["Single-player", "Co-op"]`. Leave `classes: []` for the four original
classes. Otherwise list every [class](/maps/#by-class) the release supports,
including any extra ones. For a change to just the Assassin’s crossbow,
use `classes: ["Assassin"]`.

Set `download.primary` to the download URL. If it opens a web page instead
of downloading a file, put `file: false` under `download`. For a direct
file, [measure the archive](#archive) before submitting it.

For a collection, name the folder to extract in the notes. For a lost
release, remove the whole `download` block and cite the surviving
announcement in `sources`.

Put the example JPEG at `static/images/your-map/entrance.jpg`. Use `alt` to
describe the scene and `caption` for location or credit. The first screenshot
also appears in link previews. Omit `screenshots` if you do not have an
image you may publish. With permission, use `readme: |` followed by indented
lines for verbatim text. Otherwise link the author's readme.

### Report a playtest {#playtest}

Give the test date, engine version, operating system and how far you got.
If the game stopped, include the error. For example, the
[first Rino pack](/maps/mission-pack-by-rino/) was checked like this:

```yaml
verified: "2026-12-17"
verifiedAgainst: >-
  Hexenwail 0.8.1.6 Linux ZIP,
  retail Hexen II 1.11:
  loaded rinoxxx and returned
  to Blackmarsh. Later maps
  not tested.
```

Put both fields beside `released`, not inside `download`. Keep `released`
as the original release date. If you only checked the file’s checksum,
leave both test fields out.

### Get the byte count and SHA-256 {#archive}

Use the **unopened download**, not the BSP inside it. Try these commands
in the folder containing [Ahumado’s Skull](/maps/ahumados-skull/), then
substitute your own filename.

**PowerShell**

```powershell
(Get-Item -LiteralPath 'ahumado.zip').Length
(Get-FileHash -LiteralPath 'ahumado.zip' -Algorithm SHA256).Hash
```

**Linux**

```sh
wc -c < 'ahumado.zip'
sha256sum 'ahumado.zip'
```

The first line gives `1868919`, so write `size: "1,868,919 bytes"`.
Copy just the 64 hex digits from the second line into `sha256`. Uppercase
and lowercase both work. [Compare with the submitted example](https://github.com/hexenwail/hexenwail.github.io/blob/main/content/maps/ahumados-skull.md).

Download each proposed mirror into a separate folder and repeat the check.
Set `file: true` on a mirror only if **both** values match. A ZIP repacked
with the same maps can have a different checksum. Link that version under
`sources` instead. For a mirror’s landing page, omit `file` so the weekly
check opens the page without hashing its HTML.

### Capture a screenshot {#screenshot}

Set Hexenwail to at least **1600×900**, frame the scene and press **F12**
(default binding). Look for `Wrote shots/…png` in the console. For the base
game on a fresh Linux install, open `~/.local/share/hexen2/data1/shots/`.

In that folder, use ImageMagick 7 to make a separate JPEG. Substitute the
PNG name from the console and choose an unused output name:

```sh
magick demo1_12-17-2026_16-11-47.png -strip -quality 85 entrance.jpg
magick identify -format '%wx%h\n' entrance.jpg
wc -c < entrance.jpg
```

The Blackmarsh example gave `1600x900` and `192426` bytes (Hexenwail
0.8.1.6, ImageMagick 7.1.2-36, Linux, 2026-12-17). If either dimension
is too small, retake the shot at a higher resolution. If the JPEG is
**400,000 bytes or more**, repeat from the original PNG with a lower
quality, such as `80`, and check again. Open the JPEG before sending it.

## Adding news

Use `content/news/` and include the title, date, authors and tags. Write the
opening paragraph above the summary break and the rest of the post below it.
Leave `release` blank unless the release has a database page. Then use its
filename from `content/maps/` without `.md`. For example,
`release: "privateers-hold"` links to [Privateer's Hold](/maps/privateers-hold/).
Keep the installation instructions on the database page so they only need updating once.

For a lead image that also appears in link previews, uncomment `ogImage`
in the news template and supply the path relative to `static/` and the
alt text. The site reads the dimensions from the image.

## Adding a tutorial

Use `content/modding/` for workflows that span multiple steps. Put individual
entity settings and examples in the [entity reference](#adding-an-entity).
For a guide, include:

- `authors` — your byline, for example `["River"]`.
- `updated` — the date you last edited the guide, in `YYYY-MM-DD` format.
- `verified` / `verifiedAgainst` — the date you tested the steps (`YYYY-MM-DD`)
  and the engine and tool versions you tested. Fill in both before previewing.
- `entities` — the exact classnames you explain, for example `["func_door"]`.
  The [cross-index](/reference/#cross-index) and **Related guides** link
  back to your article. To send readers straight to an exercise, write
  `[door](/reference/func_door/)` under its `##` or `###` heading. Link it
  in two exercises and both appear. You don't need to list every entity
  in an example map: [editable maps](/reference/#source-maps) are indexed separately.

## Adding an entity

Copy `data/entities/func_door.yaml` to `data/entities/<classname>.yaml`.
Use a lowercase filename and the game's exact spelling in `name`. Set `category`,
`summary`, `body` and a worked `.map` snippet in `example`. List `keys` with their
type, default and meaning, and link other classnames in `related`.

Remove the old `games`, `spawnflags` and `ravenMaps` before generating the new
ones. The command at the top of `scripts/entity-facts.py` reads your own game
files; add `--write` to update the data. Supply **all three** PAKs together, or
omit them all to leave the counts alone. Explain each flag in `desc` before
building. Never commit the PAKs. If you don't have them, send the class name
and example in an issue and we'll run the extraction.

## Style

- The title is the page heading. Start sections with `##` and subsections with `###`.
- [Screenshots](#screenshot): use JPEG, at least 1600 pixels wide and 900 high,
  under 400,000 bytes.
- Credit authors by the name they use, and link their own site over ours.
- Date anything that can go stale.
- Write in plain sentences. This is documentation, not marketing.

## Licensing

The website has no blanket licence for its code or prose. The engine's GPL does not
cover everything on this site. Submit your own work or include the source and
permission to publish it. If permission is unclear, send a link instead of a copy.
Third-party maps, mods and tools keep their own terms.

Tell us which parts are yours and what we may do with them. For example:
“Credit River. You may edit, publish and archive my tutorial with attribution.
Please link to the original screenshots instead of copying them.”
