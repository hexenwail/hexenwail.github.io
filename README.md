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

The site is served from the root of `https://hexenwail.github.io/`. The workflow's
`SITE_BASE_URL` sets that address, so feeds, sitemap, canonical tags, the legacy
redirect pages and the `/blog/` stubs all point at it.

`hugo.toml` still names `hexenworld.org` as canonical. That was the community hub's
planned end state, from before the site carried Hexenwail's name, and whether a
Hexenwail-branded site should move to that domain is a decision for the maintainer, not
something this merge settled. The two ways out:

- **Move to hexenworld.org:** point the domain at GitHub Pages, add `static/CNAME`
  containing `hexenworld.org`, and delete the `SITE_BASE_URL` override. Be aware that a
  custom domain on an organisation's user site applies to its project sites too, so the
  engine's browser build would move from `hexenwail.github.io/hexenwail/` to
  `hexenworld.org/hexenwail/` (GitHub redirects the old address).
- **Stay here:** set `baseURL` in `hugo.toml` to `https://hexenwail.github.io/` and
  delete the override, so a local `make build` produces the same URLs as the deploy.

A subdirectory deployment is a genuinely different build from a root one (every
internal link gains the prefix), so CI still builds one and `check-links.py
--base-path` validates it. Note that `relativeURLs` is *not* the tool for that case:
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

## Why it is built this way

Two Hexen II community hubs have died: Raven's official hexenworld.com (dynamic; absorbed
into GameSpy in 2002, gone) and hexenworld.org (WordPress; offline since ~March 2025). The
only Hexen II resource still standing after two decades is Inky's hand-written static
Mapping Corner. That is an architecture argument, and this repo takes it:

- **Static output only.** No database, no server-side code. Servable from a plain file
  host, or from the Wayback Machine, unchanged.
- **Content in git** as Markdown and YAML. Fork the repo, keep the site.
- **No JavaScript required** for any content page.
- **Nothing that rots quietly.** Every outbound link carries a `verified:` date; every
  download carries a checksum and two mirrors.

## Layout

```
hugo.toml                     site config, menus, taxonomies
content/
  _index.md                   home page front matter (title, description, og image)
  news/                       dated posts, feeds RSS + Atom
  play/                       get the game → engines → config → classes → troubleshooting
  maps/                       one file per release; drives the database
  modding/                    tutorials; each declares `entities:` in front matter
  reference/_content.gotmpl   content adapter: data/entities.yaml → /reference/<name>/
  community/                  directory (data-driven)
  files/                      downloads (data-driven)
  archive/                    preservation policy, history, interviews
data/
  entities.yaml               entity schema → generated reference pages
  files.yaml                  download catalogue
  community.yaml              places / projects / people / servers
layouts/                      no theme; templates live here
  home.html                   the Hexenwail landing page, plus latest news
  _partials/blog-stubs.html   the /blog/ redirect stubs (see below)
static/css/main.css           one stylesheet, no external fonts
static/screenshot.jpg         landing-page screenshot, kept at its old URL
```

## The generated things worth noticing

1. **`/reference/`** — entity pages are generated at build time from `data/entities.yaml`
   by `content/reference/_content.gotmpl`. The old hexenworld.com had ~150 hand-written
   HTML pages here and they all died together. Adding an entity is now one YAML record.

2. **The entity → tutorial cross-index** — Inky's best idea, automated. Tutorials declare
   `entities: [...]` in their front matter; `layouts/reference/section.html` inverts those
   declarations into a table. It cannot disagree with the tutorials because it is derived
   from them.

3. **`/moved/` — the old-link map.** `data/oldlinks.yaml` records the legacy paths people
   still link to (`hexenworld.com/h2entities/`, `/walk/`, `/siege/`, `hexenworld.org/downloads/`,
   …). From that one file Hugo generates a landing page per path, the human-readable table
   at `/moved/`, a **redirect page at each legacy path itself**, and the server rules in
   `_redirects` and `.htaccess`. They all share `partials/legacy-slug.html`, so a redirect
   can never point at a page that does not exist — CI asserts exactly that, and separately
   asserts that every legacy path really got its redirect page. Where we have an equivalent
   page the visitor is sent there; where we do not, they get the Wayback capture and an
   explanation rather than a 404.

   The redirect pages are the part that actually moves people, and they are plain HTML.
   `_redirects` and `.htaccess` are an optimisation for hosts that read them — such a host
   issues a real 301 — but nothing depends on the server understanding anything, so the old
   links keep working from nginx, a plain file server, a USB stick or a Wayback capture
   alike. The previous two Hexen II hubs died together with their server configuration.

   Deep paths under a legacy prefix (`/walk/secrets.html`) cannot be enumerated and fall
   through to `layouts/404.html`, which explains the situation and points at `/moved/`
   instead of showing a bare error.

4. **Search.** `layouts/home.searchindex.json` emits a static index at build time; the
   search page is ~90 lines of vanilla JS with no dependency and no query leaving the
   browser. Entity *key names and spawnflag names* are indexed explicitly, because those
   live in template-rendered tables rather than page text — searching `START_OPEN` or
   `mdl_debris` is the realistic case. With JS off, the page still lists every entity,
   tutorial, release, guide and tag.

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

`noindex = true` in `hugo.toml` puts `<meta name="robots" content="noindex, nofollow">`
on every page; it was added while the content was placeholder. The content has since
been written for real (blog pull requests #1 to #14), so whether to delete that line is
a decision for the maintainer. The **home page is the exception**: it sets
`noindex: false` in `content/_index.md`, because it is the Hexenwail landing page, which
was indexed before the merge and must stay that way.

Note that `robots.txt` is *not* the mechanism and must not become one. It now sits at
the root of `hexenwail.github.io`, so it governs every project site on the host, the
engine's browser build included; and blocking a crawler hides the noindex tag rather
than the page, so a blocked-but-linked URL can still be listed, as a bare link with no
description. `layouts/robots.txt` says so, at length, to whoever tries.

## Checks

`scripts/check-links.py` runs offline and fails the build on:

- an internal link that resolves to no built page (in *either* build mode: relative
  hrefs are resolved against the page directory, as a browser would)
- a `_redirects` rule pointing at a `/moved/` page that does not exist
- a legacy path from `data/oldlinks.yaml` without its redirect page
- a page without its `/blog/` redirect stub, or a stub that points anywhere but its page
- anything built under `/hexenwail/`
- a download without a 64-char SHA-256, or with fewer than two links
- an outbound link record missing a `verified:` date, or older than `--max-age` (180d)

`scripts/check-feeds.py` checks the RSS, Atom and sitemap files; `scripts/test_*.py` are
the unit tests for the checkers. CI (`.github/workflows/ci.yaml`) runs all of it on
every pull request, plus the Nu HTML validator, in four build modes: canonical,
portable, the published root build, and a subdirectory build. `--external`
additionally HEADs every outbound URL; that runs on a weekly schedule, not per commit,
because a third-party host being down should not block a typo fix from merging.
