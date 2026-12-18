# hexenwail.github.io

The one website for Hexenwail: the engine's landing page and the Hexen II community
site (news, play guide, maps, modding tutorials, entity reference, community directory,
archive, search, and the Hammer of Thyrion pages Hexenwail descends from), built by Hugo
from this repository and served at <https://hexenwail.github.io/>.

It used to be two sites. This repository held a single hand-written `index.html`, and
the community site was the separate `hexenwail/blog` repository, served from
`https://hexenwail.github.io/blog/`. The blog's full history was merged in here
(`git log --follow` works on every file it brought), the landing page became the Hugo
home page (`layouts/home.html`), and every old `/blog/` URL still lands on its page.

| Was | Is now |
|---|---|
| `https://hexenwail.github.io/` (index.html) | `https://hexenwail.github.io/`, same content, rendered by Hugo |
| `https://hexenwail.github.io/screenshot.jpg` | unchanged |
| `https://hexenwail.github.io/blog/<path>` | `https://hexenwail.github.io/<path>`, with a redirect stub left at the old address |
| `https://hexenwail.github.io/blog/index.xml`, `atom.xml` | `https://hexenwail.github.io/index.xml`, `atom.xml` (no redirect, see below) |
| `https://hexenwail.github.io/hexenwail/` | unchanged: the engine repository's own Pages site, the browser build |

`/hexenwail/` belongs to the engine repository, and GitHub serves it ahead of anything
this site builds there. Nothing here may generate that path; `check-links.py` fails the
build if anything does.

## Build

```sh
make serve       # dev server on :1313
make build       # canonical build
make portable    # subdirectory-safe build (relative URLs)
make check       # build + link/consistency/feed checks
```

No theme module, no npm, no plugins. Hugo binary + this repo = the site. The checker
wants PyYAML; without it the data checks are skipped with a warning rather than failing.

## Publishing

The site is built and hosted entirely by GitHub Pages, from the **publish** workflow
(`.github/workflows/pages.yaml`). There is no server, so contributing needs a merged
pull request and nothing else: no account anywhere, no ssh key, no shell, and nothing
for anyone to hold credentials to.

```sh
gh workflow run publish --repo hexenwail/hexenwail.github.io
```

or the **publish** workflow from the Actions tab. It builds, runs the link checks and
deploys. A failed check publishes nothing and leaves the live site standing.

**It is manual on purpose.** Merging is a conversation between contributors; publishing
is a decision, and it stays one. Adding `push: branches: [main]` to
`.github/workflows/pages.yaml` is the single line that would make every merge go live.
That includes the home page: an edit to the landing page is not live until someone runs
the workflow.

The repository's Pages source must be set to **GitHub Actions** (not "deploy from a
branch") for the workflow's deployment to be the one served.

### Where it is served from

The site is served from the root of `https://hexenwail.github.io/`, and it stays there:
the maintainer decided on 2026-12-12 not to move it to `hexenworld.org`. `baseURL` in
`hugo.toml` and the workflow's `SITE_BASE_URL` both name that address, so a local
`make build` produces the same URLs as the deploy, and feeds, sitemap, canonical tags,
the legacy redirect pages and the `/blog/` stubs all point at it. (A custom domain on an
organisation's user site would also move its project sites, the engine's browser build at
`/hexenwail/` included, which is one reason not to add one.)

A subdirectory deployment is a genuinely different build from a root one (every
internal link gains the prefix). Pass the same URL to Hugo's `--baseURL` and
`check-links.py --base-url`, e.g. `https://example.org/sub/`. Both default
to `hugo.toml`. Note that `relativeURLs` is *not* the tool for that case:
combined with a subdirectory baseURL, Hugo emits the prefix twice and every link breaks.
It is for the case where the subdirectory is unknown, such as a USB stick or a Wayback
capture, and it is checked separately.

Residual risk worth knowing: Hugo renders `layouts/` from this repo, and Go templates
are not a sandbox. Content and data changes are inert; a pull request that edits
`layouts/` runs code in the build, so review it as code. The blast radius is an
ephemeral GitHub runner rather than a machine anyone owns, which is much of the reason
to host it this way.

`make publish-local` copies the working tree to a file host, skipping GitHub. It
predates the move to GitHub Pages and does not touch the live site.

**Two build modes.** `build` emits root-absolute URLs for the real domain. `portable`
sets `relativeURLs`, so every link resolves relative to its own page and the site works
unchanged from a subdirectory — copyparty, a USB stick, a Wayback capture. Both modes are
checked in CI, because "servable from a plain file host" is a claim that rots silently
unless something tests it.

## Continuity and restore

GitHub administers the `github.io` domain, DNS and automatic HTTPS. There is no
separate registrar bill or DNS password. On 2026-12-17 the organisation had two
owners and the site had two repository admins. On handoff, check **People →
Owners**, **Settings → Collaborators and teams** and **Pages**. Keep two people
able to administer and publish before removing anyone's access. Use individual
accounts and recovery codes, not a shared token.

A private Forgejo pull mirror of `hexenwail/hexenwail.github.io` syncs every
eight hours. Ask the mirror operator for read access; this is a recovery copy,
not a second publishing target. On a new host, clone the mirror with
`git clone "$MIRROR_URL" site`, compare its `main` with the intended revision
and run `make check` inside `site`. A mirror follows deletions too. Keep an
independent copy of each deployed tree, not just the latest branch.

After publishing, back up the **successful publish** run, not the most recent
CI run. Before the 90-day artifact expires, set `RUN_ID` to that run number
and `MIRROR` to the private `owner/repository` on your authenticated Forgejo.
The publish job downloads the uploaded archive, restores it and compares every
file with the checked build before deployment. From its summary or log, copy the source
revision into `REV` and the uncompressed `artifact.tar` SHA-256 into `TAR_SHA`.
Keep both with the run ID outside Actions. The ZIP digest shown by GitHub is
**not** this checksum. Work from that revision and use a fresh directory for
each snapshot. A draft holds the built tree separately from the mirrored refs;
**do not publish it or create a tag on the mirror**.

```sh
set -e
test "$(git rev-parse HEAD)" = "$REV"
gh run download "$RUN_ID" -R hexenwail/hexenwail.github.io -n github-pages -D snapshot
(cd snapshot && printf '%s  artifact.tar\n' "$TAR_SHA" | sha256sum -c -)
gzip -n snapshot/artifact.tar
(cd snapshot && sha256sum artifact.tar.gz > SHA256SUMS)
tea releases create --repo "$MIRROR" --draft --tag "pages-$RUN_ID" \
  --target "$(git rev-parse HEAD)" --title "Pages snapshot $RUN_ID" \
  --note "https://github.com/hexenwail/hexenwail.github.io/actions/runs/$RUN_ID" \
  -a snapshot/artifact.tar.gz -a snapshot/SHA256SUMS
```

For a restore, download the two attachments from the private `pages-<run ID>`
draft into a new `backup/` directory, not the original `snapshot/`. Check the
digest against the one retained at upload as well as the downloaded manifest.

```bash
set -eo pipefail
(cd backup && sha256sum -c SHA256SUMS)
test "$(gzip -dc backup/artifact.tar.gz | sha256sum)" = "$TAR_SHA  -"
mkdir restored
tar -xzf backup/artifact.tar.gz -C restored
python3 scripts/check-links.py --public restored
python3 scripts/check-feeds.py --public restored
python3 -m http.server --bind 127.0.0.1 --directory restored 8000
```

Check `/`, `/files/`, `/reference/` and a legacy path at `http://127.0.0.1:8000/`.
If the old host is gone, serve `restored/` at the root of a static server.
`/hexenwail/` is a different project.

The **Wayback capture** workflow submits the live homepage every quarter or
on manual dispatch. It requires a replay URL dated within the last day.
Review the run summary and [Wayback calendar](https://web.archive.org/web/*/https://hexenwail.github.io/):
open the capture and follow a guide, not just the calendar marker. If submission
fails, use [Save Page Now](https://web.archive.org/save/) while signed in and
record the resulting URL. Review owner and mirror access and repeat the restore
each quarter as well. A [captured home page](https://web.archive.org/web/20261213194342/https://hexenwail.github.io/)
does **not** preserve the whole tree. Uploading a complete snapshot to an
Internet Archive item requires an authorised account and redistribution rights.

## Why it is built this way

Two Hexen II community hubs have died: Raven's official hexenworld.com (redirecting to
PlanetHeretic by July 2000) and hexenworld.org (WordPress; offline since ~March 2025). The
only Hexen II resource still standing after two decades is Inky's hand-written static
Mapping Corner. That is an architecture argument, and this repo takes it:

- **Static output only.** No database, no server-side code. Servable from a plain file
  host, or from the Wayback Machine, unchanged.
- **Content in git** as Markdown and YAML. Fork the repo, keep the site.
- **No JavaScript required** for any content page.
- **Nothing that rots quietly.** Community directory records carry a `verified:` date;
  downloads have a byte count, SHA-256 and distinct links, not necessarily two mirrors.

## Layout

```
hugo.toml                     site config, menus, taxonomies
content/
  _index.md                   home page front matter (title, description, og image)
  news/                       dated posts, feeds RSS + Atom
  play/                       get the game → engines → config → classes → troubleshooting
  maps/                       one file per release; drives the database
  modding/                    tutorials; each declares `entities:` in front matter
  reference/_content.gotmpl   content adapter: data/entities/*.yaml → /reference/<name>/
  raven-maps/_content.gotmpl  reverse lookup: shipped BSP → entity counts
  community/                  directory (data-driven)
  files/                      downloads (data-driven)
  archive/                    preservation policy, history, interviews
data/
  entities/                   one YAML file per entity
  files.yaml                  download catalogue
  community.yaml              places / projects / people / servers
layouts/                      no theme; templates live here
  home.html                   the Hexenwail landing page, plus latest news
  _partials/blog-stubs.html   the /blog/ redirect stubs (see below)
static/css/main.css           one stylesheet, no external fonts
static/screenshot.jpg         landing-page screenshot, kept at its old URL
```

## The generated things worth noticing

1. **`/reference/`** — `content/reference/_content.gotmpl` generates each page from
   `data/entities/<classname>.yaml`. Run `scripts/entity-facts.py` as described in
   its header to check the games, flags and placement counts against local sources.
   `--vanilla` also detects missing base-game declarations. Hugo requires a
   shipped example or a tutorial for each record and checks exact classname case.
   `/raven-maps/` lists the same placements by map without shipping game data.

2. **The [entity → tutorial cross-index](https://hexenwail.github.io/reference/#cross-index).**
   List the classnames a tutorial explains in `entities: [...]`. Link to the
   entity from each exercise under a level-two or level-three heading. The
   index and the entity's **Related guides** then point to those headings
   instead of the top of the tutorial.

3. **`/moved/` — the old-link map.** `data/oldlinks.yaml` records the legacy paths people
   still link to (`hexenworld.com/h2entities/`, `/walk/`, `/siege/`, `hexenworld.org/downloads/`,
   …). The original address, its former `/moved/<host>/…` explanation page
   and both `/blog/` bookmarks now lead straight to the replacement. For a
   page with no replacement, omit `to:`. Readers land on that entry in
   `/moved/`, beside the Wayback link. The directory also lists individual
   Spirit Shrine chapters, since the original image-map menu needs frames.

   The redirect pages are the part that actually moves people, and they are plain HTML.
   `_redirects` and `.htaccess` are an optimisation for hosts that read them — such a host
   issues a real 301 — but nothing depends on the server understanding anything, so the old
   links keep working from nginx, a plain file server, a USB stick or a Wayback capture
   alike. The previous two Hexen II hubs died together with their server configuration.

   To preserve a known deep bookmark, record the original path and a dated
   capture. Unknown paths on GitHub Pages fall through to `layouts/404.html`.

4. **Search.** `layouts/home.searchindex.json` emits a static index at build time; the
   search page is ~90 lines of vanilla JS with no dependency and no query leaving the
   browser. Entity *key names and spawnflag names* are indexed explicitly, because those
   live in template-rendered tables rather than page text — searching `START_OPEN` or
   `mdl_debris` is the realistic case. Community results point to individual entries.
   Keep a server's `id` stable when its name, version or address changes: mod guides
   link directly to it. With JS off, the page still lists every entity, tutorial,
   release, guide and tag.

5. **`/blog/`, the site's previous address.** Until it was merged into this repository
   the community site was the `hexenwail/blog` repository, served as a project site at
   `https://hexenwail.github.io/blog/`. `layouts/_partials/blog-stubs.html` runs for every
   page that renders HTML and writes `public/blog/<path>`: a page with a meta refresh, a
   canonical link and a `location.replace` script (which keeps a `#fragment`) pointing at
   `/<path>`. Legacy alias paths get one too, pointing straight at their final page.
   `check-links.py` asserts both directions: every page has its stub, and every stub lands
   on a real page that is not itself a redirect. Feeds (`/blog/index.xml` and friends)
   have no stub, since a feed cannot carry a meta refresh; subscribers need the new
   address, `https://hexenwail.github.io/index.xml`.


## Search engines

The site is indexed. The site-wide `noindex = true` that was in `hugo.toml` while the
content was placeholder was removed on 2026-12-12, at the maintainer's request, once the
content was real (blog pull requests #1 to #14). A single page can still opt out with
`noindex: true` in its front matter (`layouts/baseof.html`). Redirect pages (Hugo
aliases and the `/blog/` stubs) always carry `noindex`, so only the real pages are listed.

Note that `robots.txt` is *not* the mechanism and must not become one. It now sits at
the root of `hexenwail.github.io`, so it governs every project site on the host, the
engine's browser build included; and blocking a crawler hides the noindex tag rather
than the page, so a blocked-but-linked URL can still be listed, as a bare link with no
description. `layouts/robots.txt` says so, at length, to whoever tries.

## Checks

`scripts/check-links.py` runs offline and fails the build on:

- a broken internal link or fragment, including absolute links to the same host
  (the browser game under `/hexenwail/` belongs to a separate Pages site)
- a canonical URL, link preview or bookmark redirect pointing outside the deployment
- a `_redirects` rule pointing at a missing page or outside the deployment
- a legacy bookmark without a redirect to its recorded destination
- a page without its `/blog/` redirect stub, or a stub that points anywhere but its page
- anything built under `/hexenwail/`
- a download without a positive integer byte count, 64-digit SHA-256 or distinct links
- a direct map file or mirror without an exact size and SHA-256, or a shared
  download URL with conflicting checksums or byte counts
- a missing, extra, duplicate or incorrect checksum in `files/sha256sums.txt`
  (one per distinct filename for direct downloads, including maps)
- a filename and its `sha256:` checksum that can't be found together in a
  single Downloads or Maps & Mods search result
- a missing, future or stale community verification date (`--max-age`, default 180 days)
- a community destination without a public URL, or a GitHub project missing
  its last commit date or checked before that commit

`scripts/check-feeds.py` checks the RSS, Atom and sitemap files; `scripts/test_*.py` are
the unit tests for the checkers. CI (`.github/workflows/ci.yaml`) runs all of it on
every pull request, plus the Nu HTML validator, in four build modes: canonical,
portable, the published root build, and a subdirectory build. The weekly
`python3 scripts/check-links.py --external --max-age 90` sweep (Python 3.11
or newer) flags records due for quarterly review. In `data/files.yaml` it
streams each primary and each `file: true` copy, checking byte count and SHA-256.
It compares all four Hexenwail packages with GitHub's latest release and
reads the shared `SHA256SUMS` file. Each filename must appear exactly once
with the same digest. Working links to an obsolete version still fail the
sweep. Update each version, primary URL, size and checksum together, including
the shared release and checksum links. A GitHub API failure means the release could
not be verified, not that a package is obsolete.
It also checks `download.primary` in `content/maps/*.md`. For a direct file,
record `sha256` and an exact `size` such as `"359,696 bytes"`.
For a landing page, set `file: false` under `download`. The sweep opens
the page with GET but does not hash the HTML. Omit `download` when no copy
is known. A shared archive is fetched once; its checksums and exact byte
counts must agree across records.

The sweep checks Discord invites through Discord's public API, since even
expired invites can load a landing page. Rate limits fail the sweep as
unverified, not expired. The sweep also follows links in the published
[port directory](https://hexenwail.github.io/links/) and
[storefront guide](https://hexenwail.github.io/play/get-the-game/).
It checks reachability, not prices or platform support. Other references are
checked with HEAD, falling back to GET when refused. This is separate from
pull request checks so a third-party outage cannot block a typo fix.
