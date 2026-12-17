# Contributing

This repository is the whole of <https://hexenwail.github.io/>: the Hexenwail landing
page and the Hexen II community site behind it. (The community site used to be the
separate `hexenwail/blog` repository, served from `/blog/`; old links there redirect.)

Corrections, news, maps for the database and tutorials are all welcome. If you do not use
git, open an issue or say so on the Discord and someone will do the git part: that is a
normal way to contribute here. The page for readers is
[/contribute/](content/contribute.md); this file is the working detail.

## What you need

- [Hugo](https://gohugo.io/installation/) (extended edition). CI pins the version in
  `.github/workflows/ci.yaml`; anything at least that new works.
- Python 3 with PyYAML, for `make check`. Without PyYAML the link checks still run but the
  checks on `data/*.yaml` are skipped with a warning, so install it
  (`pip install pyyaml`, or your distribution's `python3-yaml`).
- `make`.

No npm, no theme module, no other dependency.

## Preview

```sh
make serve          # http://localhost:1313, rebuilds as you save
```

## Add something

From the repository root, choose **one** command and replace the example filename:

```sh
hugo new content news/my-release.md        # a news post
hugo new content maps/my-map.md            # a map or mod for the database
hugo new content modding/my-tutorial.md    # a tutorial
```

Edit the new file under `content/` before previewing. The
[contribution guide](content/contribute.md) shows how to fill in the fields.
Maps need `authors` and a `download.primary` URL (omit the whole `download`
block for a lost release). Set `file: false` for a landing page. If the
primary link or any mirror downloads a file, supply its `download.sha256`
and exact `download.size`, e.g. `"359,696 bytes"`. Use `file: true` on
mirrors only for byte-identical copies. `make check` rejects conflicting
sizes or checksums for one URL, even across the catalogue and map pages.
For a [map or mod playtest](content/contribute.md#playtest), include both
`verified` (test date, `YYYY-MM-DD`) and `verifiedAgainst` (build, system,
what worked or failed). Omit both for an untested release.
In news, leave `release` blank or use the map's
filename without `.md`. Tutorials need `verified` and `verifiedAgainst`.

Use short, lowercase names with hyphens. Keep dates in the metadata and file
extensions out of public URLs. Check the [site map](content/sitemap.md) at
`/sitemap/` in your preview. The sidebar groups engine links, community sections
and Hammer of Thyrion resources; the footer links to the full directory.
If you move a page, list its old URL in the new page's `aliases` so bookmarks still
work. `data/oldlinks.yaml` is for paths from the earlier HexenWorld sites; include
the source host and a Wayback link, not a guessed destination.

The home page is the Hexenwail landing page, in `layouts/home.html` (markup) and
`content/_index.md` (title, description, link-preview image). Engine facts there (versions,
platforms, features) should match the engine repository,
[hexenwail/hexenwail](https://github.com/hexenwail/hexenwail).

Downloads live in `data/files.yaml`. Give each platform its own entry and link
to its `id` under `/files/`. Pick a `category` from `categories` and include
`name`, `version`, `author`, `date`, `license` and a short `desc`. If the
readme gives no redistribution terms, say so rather than assuming permission.
Use a direct file URL for `primary`, an integer `bytes` and a hex `sha256`.
Include a distinct source or fallback and give each link a `label`. Mark an
additional link `file: true` only for a byte-identical download. The weekly
check fetches those files too. Leave that field out for a landing page.
In both the catalogue and map pages, labels starting with `Mirror:` or
`Alternate:` promise a matching file. `make check` rejects either label
without `file: true`. Use a descriptive label like `Release notes` for a page.
The [checksum list](https://hexenwail.github.io/files/sha256sums.txt) uses
the final part of the URL unless you set `filename:`. For an attachment or
a URL ending in `/download`, give the actual filename, not a path. Direct
map downloads are included too. Two entries with the same filename must
refer to identical bytes.
If a mirror saves those bytes under another name, put `filename:` on that
`file: true` link too. Search and the checksum list then cover both names.

To list a map, pack or mod already in [Maps & Mods](https://hexenwail.github.io/maps/),
add its `map` slug, `category` (`single-maps`, `map-packs` or `mods`), `guide` heading ID
(without `#`) and `license` under `from_maps` in `data/files.yaml`.
Keep the title, description, authors, release date, version (or game modes),
direct download, exact size (e.g. `751,872 bytes`), SHA-256 and at least one
distinct `file: true` mirror on the map page. Don't duplicate it under `entries`.

For `data/community.yaml`, record `verified:` on the day you checked the
destination, not the day you edited the file. Review at least quarterly:
open invites, check project activity and confirm server joins. A HEAD response
alone doesn't establish any of these. The weekly sweep flags dates older than
90 days; `make check` blocks dates older than 180 days or in the future.

For a server, include the exact `address` (host and port), `game` (Hexen II
or HexenWorld), `region`, `client` and `map`. Set `listing` to the public
plain-text list with one `host:port` per line, not a game address or a
directory page. The weekly check reports missing entries without contacting
the game server. Only a successful join justifies changing `verified`.

## Credit and permission

Include a credit line and the permission or licence for each new text or image
in the PR or [submission form](https://github.com/hexenwail/hexenwail.github.io/issues/new?template=site.yml).
For example: “Credit River. I wrote the guide and permit Hexenwail to edit,
publish and archive it with attribution. The linked map isn't included.”
Reviewers: keep that record with the contribution, carry the credit and
applicable terms onto the page, and link rather than reproduce anything not
covered. There is no project-wide licence grant for existing site content.

## Before you open a pull request

```sh
make check          # build, then every internal link and data file
```

It must end `no failures`. Then open the pull request against `main` of
[hexenwail/hexenwail.github.io](https://github.com/hexenwail/hexenwail.github.io). Someone reviews it;
merging does not publish anything, since the site is published by running the **publish**
workflow by hand.

`make check` follows links to headings as well as pages. If you change a heading,
keep the old anchor with `{#old-heading}` or update its links. A page has a 200 KB
budget before compression, including its local stylesheets and scripts but not images.
Give images a positive `width` and `height` and use `loading="lazy"` in
the main content. The screenshot template supplies all three.
Check the page description and the first screenshot's alt text: these appear
when someone shares the link. `make check` also checks that the preview points
to the right page and an image in the published site.

## Style

- Plain sentences. This is documentation, not marketing.
- Use the title for the page heading, `##` for sections and `###` for subsections.
- Date anything that can go stale (`updated:`, `verified:`), and for tutorials say which
  engine and tool versions you tested on (`verifiedAgainst:`).
- Screenshots: JPEG, at least 1600×900 and under 400,000 bytes.
- Credit authors by the name they use, and link their own site over ours.
- Third-party maps, mods and tools keep their own terms: the site indexes them and does not
  relicense them.
