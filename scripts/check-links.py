#!/usr/bin/env python3
"""Link and consistency checks for the built site.

Run after `hugo`. Exits non-zero on any failure so CI blocks the deploy.

Checks:
  1. Internal links, search results, fragments and images resolve in the built site.
     A page plus local styles and scripts fits in 200 KB before compression.
     Images reserve space before they load; content images use lazy loading.
     Link previews name the right page and a published image on the same site.
  2. Every legacy bookmark leads to its recorded destination.
  3. Every download in data/files.yaml has a byte count, checksum and >= 2 links.
     Direct map downloads also require a checksum and exact byte count.
     Shared download URLs must agree on both.
     Each filename and its sha256: digest find the same Files or Maps result.
  4. Every outbound link record carries a `verified:` date, and none is older
     than --max-age days (default 180). Link rot is the failure mode this whole
     site is designed around; letting it go unmeasured defeats the point.
  5. --external verifies catalogue and map downloads against SHA-256 and byte
     counts, probes map landing pages, checks Discord invites via the API
     and probes the port directory, storefronts and community links with
     HEAD, falling back to GET when refused.
     It also compares the Hexenwail packages to the latest public release.
     Server addresses are compared with their public listings, not probed.
     Off by default.
  6. Every built page has a redirect stub under /blog/ (the site's address
     before it moved to the root of hexenwail.github.io), and every stub lands
     on a page that exists. See layouts/_partials/blog-stubs.html.
  7. Nothing is built under a reserved path: /hexenwail/ is the engine
     repository's own Pages site (the browser build), which GitHub serves in
     place of anything this site puts there.

Usage:
  scripts/check-links.py [--public public] [--max-age 180] [--external]
                         [--base-url https://example.org/sub/]
"""

import argparse
import datetime as dt
import hashlib
from http.client import HTTPException
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import posixpath
import re
import sys
import tomllib
import urllib.error
from urllib.parse import unquote, urlsplit
import urllib.request

PAGE_BUDGET = 200_000
CANONICAL = re.compile(r'<link rel="canonical" href="([^"]+)"')
REFRESH = re.compile(r'<meta http-equiv="refresh" content="0; url=([^"]+)"')

# Old address of the whole site, now a directory of redirect stubs.
STUB_DIR = "blog"
# Paths another Pages site owns on this host. A file built here is shadowed.
RESERVED = ("/hexenwail/",)
SKIP_SCHEMES = ("mailto:", "tel:", "data:")

fails: list[str] = []
warns: list[str] = []


def fail(msg: str) -> None:
    fails.append(msg)


def warn(msg: str) -> None:
    warns.append(msg)


def load_yaml(path):
    try:
        import yaml  # type: ignore
    except ImportError:
        warn(f"PyYAML not installed — skipped data checks on {path}")
        return None
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def build_route_set(public: str) -> set[str]:
    routes = set()
    for dirpath, _, filenames in os.walk(public):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = "/" + os.path.relpath(full, public).replace(os.sep, "/")
            routes.add(rel)
            if fn == "index.html":
                routes.add(rel[: -len("index.html")])
    return routes


def _site_base(value):
    url = urlsplit(value)
    if (url.scheme != "https" or not url.hostname or url.username is not None
            or url.query or url.fragment):
        raise ValueError(f"expected an HTTPS site base URL, got {value!r}")
    return url._replace(path=unquote(url.path).rstrip("/"))


def strip_base(path: str, base_path: str) -> str:
    """Map a site-absolute URL onto its path inside public/.

    When the site is served from a subdirectory its baseURL carries that prefix,
    so Hugo emits /sub/play/ for a file that lives at play/. Without this the
    checker would call every link on the site broken.
    """
    if not base_path:
        return path
    if path == base_path or path == base_path + "/":
        return "/"
    if path.startswith(base_path + "/"):
        return path[len(base_path):]
    return path


class _Page(HTMLParser):
    """Read actual tags, not examples in comments or inline JavaScript."""

    def __init__(self, page):
        super().__init__()
        self.page = page
        self.in_head = False
        self.redirect = None
        self.meta = {}
        self.in_main = False
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        if self.in_head and tag == "meta":
            if (a.get("http-equiv") or "").lower() == "refresh":
                self.redirect = a.get("content") or ""
            key = a.get("property") or a.get("name")
            if key:
                self.meta[key] = (a.get("content") or "").strip()
        if self.in_head and tag == "link" and a.get("rel") == "canonical":
            self.meta["canonical"] = a.get("href") or ""
        if tag == "main":
            self.in_main = True
        if tag == "img":
            src = a.get("src") or "<img>"
            if not all(re.fullmatch(r"0*[1-9][0-9]*", a.get(k) or "") for k in ("width", "height")):
                fail(f"{self.page}: {src} needs positive image width and height")
            if self.in_main and (a.get("loading") or "").lower() != "lazy":
                fail(f'{self.page}: {src} needs loading="lazy" in main content')
        if a.get("id"):
            self.anchors.add(a["id"])
        if tag == "a" and a.get("name"):
            self.anchors.add(a["name"])
        if a.get("href"):
            stylesheet = tag == "link" and "stylesheet" in a.get("rel", "").split()
            self.links.append((a["href"], stylesheet))
        if tag in ("script", "img") and a.get("src"):
            self.links.append((a["src"], tag == "script"))

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if tag == "main":
            self.in_main = False

    def check_preview(self, routes, base):
        base_path = base.path
        canonical = self.meta.get("canonical", "")
        if self.redirect is not None:
            if (self.redirect != "0; url=" + canonical
                    or not canonical.startswith(base.geturl() + "/")):
                fail(f"{self.page}: refresh and canonical must name the same URL under {base.geturl()}/")
            return
        if self.page == "/404.html":
            return
        for key in ("description", "og:title", "og:description", "og:type", "og:image:alt"):
            if not self.meta.get(key):
                fail(f"{self.page}: missing or empty {key}")
        if self.meta.get("twitter:card") not in ("summary", "summary_large_image"):
            fail(f"{self.page}: missing or invalid twitter:card")

        expected = base_path + self.page.removesuffix("index.html")
        try:
            url = urlsplit(canonical)
            image = urlsplit(self.meta.get("og:image", ""))
        except ValueError as exc:
            fail(f"{self.page}: malformed preview URL: {exc}")
            return
        if (url.scheme != base.scheme or url.netloc != base.netloc or url.query or url.fragment
                or unquote(url.path) != expected):
            fail(f"{self.page}: expected canonical URL {base.scheme}://{base.netloc}{expected}, got {canonical!r}")
        if self.meta.get("og:url") != canonical:
            fail(f"{self.page}: og:url must match the canonical URL")
        path = unquote(image.path)
        if (image.scheme != "https" or image.netloc != url.netloc or not path.startswith(base_path + "/")
                or not path.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif"))
                or strip_base(path, base_path) not in routes):
            fail(f"{self.page}: og:image must point to a published image on this site: {image.geturl()}")


def _check_fragment(page, href, resolved, fragment, anchors):
    if fragment.lower() != "top" and fragment not in anchors[resolved]:
        fail(f"broken fragment: {page} -> {href} (no #{fragment} in {resolved})")


def _search_downloads(doc):
    # Search lowercases descriptions, but expects keywords already in lowercase.
    keywords = doc.get("x")
    if not isinstance(keywords, str):
        return
    if doc.get("s") == "files" and isinstance(doc.get("d"), str):
        names = doc["d"].lower().split(" / ")
    elif doc.get("s") == "maps":
        names = keywords.splitlines()
    else:
        return
    for match in re.finditer(r"(?<!\S)sha256:([0-9a-f]{64})(?!\S)", keywords):
        for name in names:
            yield name, match[1]


def _check_search_links(public: str, anchors: dict, sums) -> int:
    index = "search-index.json"
    try:
        with open(os.path.join(public, index), encoding="utf-8") as fh:
            data = json.load(fh)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"{index}: invalid JSON: {exc}")
        return 0
    docs = data.get("docs") if isinstance(data, dict) else None
    if not isinstance(docs, list) or not docs:
        fail(f"{index}: expected a nonempty docs array")
        return 0

    seen = set()
    missing = {(name.lower(), digest): name for name, digest in sums.items()} if sums else {}
    for i, doc in enumerate(docs):
        source = f"{index} docs[{i}]"
        href = doc.get("u") if isinstance(doc, dict) else None
        if not isinstance(href, str) or not href.strip():
            fail(f"{source}: missing or invalid result URL (u)")
            continue

        # search.html resolves new URL(doc.u, indexUrl), not against /search/.
        # The index is at the site root in every build. A leading slash or
        # traversal above it would lose the portable site's mount point.
        try:
            url = urlsplit(href)
        except ValueError as exc:
            fail(f"{source}: invalid result URL {href!r}: {exc}")
            continue
        path = posixpath.normpath(unquote(url.path))
        if (url.scheme or url.netloc or not url.path or "\\" in url.path
                or path.startswith(("/", "../")) or path == ".."):
            fail(f"{source}: expected a site-local, index-relative URL, got {href!r}")
            continue
        resolved = "/" if path == "." else "/" + path
        if resolved not in anchors or url.path.endswith("/"):
            resolved = posixpath.join(resolved, "index.html")
        if resolved not in anchors:
            fail(f"broken search result: {source} -> {href} (no HTML page at {resolved})")
            continue

        fragment = unquote(url.fragment)
        key = (resolved, url.query, fragment)
        if key in seen:
            fail(f"{source}: duplicate search result destination: {href}")
        seen.add(key)
        if fragment:
            _check_fragment(source, href, resolved, fragment, anchors)
        elif "#" in href:
            fail(f"{source}: empty fragment in {href}")
        if missing:
            for pair in _search_downloads(doc):
                missing.pop(pair, None)
    for (_, digest), name in missing.items():
        fail(f"{index}: no Files or Maps result for {name} and sha256:{digest} together")
    return len(docs)


def check_internal_links(public: str, routes: set[str], base, expected_sums=None) -> int:
    checked = 0
    anchors = {}
    fragments = []
    asset_sizes = {}
    for path, page in _html_files(public):
        doc = _Page(page)
        with open(path, "rb") as fh:
            raw = fh.read()
        doc.feed(raw.decode("utf-8"))
        doc.close()
        doc.check_preview(routes, base)
        anchors[page] = doc.anchors
        size = len(raw)
        folder = base.path + posixpath.dirname(page)
        assets = set()
        for href, is_asset in doc.links:
            if href.startswith(SKIP_SCHEMES):
                continue
            try:
                url = urlsplit(href)
            except ValueError as exc:
                fail(f"{page}: malformed link {href!r}: {exc}")
                continue
            target = unquote(url.path)
            fragment = url.fragment
            if url.netloc:
                if url.hostname != base.hostname:
                    continue
                target = target or "/"
                # Project Pages sites on this host are separate builds.
                if target.startswith(RESERVED):
                    continue
            if not target and not fragment:
                continue
            checked += 1
            if not target:
                resolved = page
            else:
                path = posixpath.normpath(posixpath.join(folder, target))
                if base.path and path != base.path and not path.startswith(base.path + "/"):
                    fail(f"broken internal link: {page} -> {href} (outside {base.path}/)")
                    continue
                resolved = strip_base(path, base.path)
            if resolved not in routes and resolved + "/" in routes:
                resolved += "/"
            if resolved not in routes:
                fail(f"broken internal link: {page} -> {href} (resolved {resolved})")
                continue
            if resolved.endswith("/"):
                resolved += "index.html"
            if is_asset:
                assets.add(resolved)
            if fragment and resolved.endswith(".html"):
                fragments.append((page, href, resolved, unquote(fragment)))

        for asset in assets:
            if asset not in asset_sizes:
                asset_sizes[asset] = os.path.getsize(os.path.join(public, asset.lstrip("/")))
            size += asset_sizes[asset]
        if size > PAGE_BUDGET:
            fail(f"{page}: {size} bytes including CSS and JS (budget {PAGE_BUDGET})")

    # A link can point into a page we hadn't visited yet.
    for page, href, resolved, fragment in fragments:
        _check_fragment(page, href, resolved, fragment, anchors)
    sums = None
    if expected_sums is not None or "/files/sha256sums.txt" in routes:
        sums = _check_site_sums(public, expected_sums)
    if "/search-index.json" in routes:
        checked += _check_search_links(public, anchors, sums)
    elif sums:
        fail("search-index.json: missing search index for files/sha256sums.txt")
    return checked


def check_redirects(public: str, routes: set[str], base_path: str = "") -> int:
    path = os.path.join(public, "_redirects")
    if not os.path.exists(path):
        warn("_redirects was not generated")
        return 0
    n = 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            target = parts[1].partition("#")[0]
            if not target.startswith(base_path + "/") or target.startswith("//"):
                fail(f"_redirects must stay under {base_path}/: {line}")
                continue
            dest = strip_base(target, base_path)
            n += 1
            if dest not in routes:
                fail(f"_redirects points at a page that does not exist: {line}")
    return n


def check_aliases(public, oldlinks_yaml, base_path="") -> int:
    """Both the original bookmarks and the old explanation pages must work."""
    if not oldlinks_yaml:
        return 0
    n = 0
    for rec in oldlinks_yaml:
        frm = rec.get("from")
        if not frm:
            fail("oldlinks: record with no `from:`")
            continue
        slug = posixpath.splitext(frm.strip("/"))[0]
        paths = [frm, f"/moved/{rec['host']}/{slug}/"]
        paths.extend(frm + chapter["file"] for chapter in rec.get("chapters", []))
        expected = rec.get("to") or "/moved/#" + frm.strip("/")
        for path in paths:
            n += 1
            alias = Path(public, path.lstrip("/"))
            if path.endswith("/"):
                alias /= "index.html"
            if not alias.is_file():
                fail(f"legacy path '{path}' has no redirect page (alias missing)")
                continue
            target = _redirect_target(alias.read_text(encoding="utf-8"))
            if not target or strip_base(_url_path(target), base_path) != expected:
                fail(f"legacy path '{path}' redirects to {target}, expected {expected}")
    return n


def _html_files(public: str):
    for dirpath, _, filenames in os.walk(public):
        for fn in filenames:
            if fn.endswith(".html"):
                full = os.path.join(dirpath, fn)
                yield full, "/" + os.path.relpath(full, public).replace(os.sep, "/")


def _url_path(url: str) -> str:
    """Path component of an absolute or root-relative URL."""
    return re.sub(r"^[a-z][a-z0-9+.-]*://[^/]+", "", url) or "/"


def _redirect_target(html: str):
    """Where a redirect page sends the visitor, or None for a real page."""
    m = REFRESH.search(html)
    return m.group(1) if m else None


def check_blog_stubs(public: str, routes: set[str], base_path: str = "") -> int:
    """/blog/<path> must forward to /<path>, for every page the site builds.

    The stubs are generated per page by the templates, so a page whose layout
    stops calling the partial, or a stub whose target drifts, would only show
    up as a dead bookmark months later. Both directions are checked: coverage
    (each page has its stub) and soundness (each stub lands on a page).
    """
    prefix = "/" + STUB_DIR + "/"
    n = 0
    for full, rel in _html_files(public):
        with open(full, encoding="utf-8") as fh:
            html = fh.read()
        if rel.startswith(prefix):
            n += 1
            target = _redirect_target(html)
            canon = CANONICAL.search(html)
            if not target or not canon or canon.group(1) != target:
                fail(f"blog stub {rel}: needs a refresh and a canonical link to the same URL")
                continue
            if "location.replace(" not in html:
                fail(f"blog stub {rel}: missing the location.replace script")
            dest = strip_base(_url_path(target).partition("#")[0], base_path)
            dest_file = dest + "index.html" if dest.endswith("/") else dest
            if dest not in routes:
                fail(f"blog stub {rel} points at a page that does not exist: {target}")
            elif dest.startswith(prefix):
                fail(f"blog stub {rel} points back into /{STUB_DIR}/: {target}")
            else:
                with open(os.path.join(public, dest_file.lstrip("/")), encoding="utf-8") as fh:
                    if _redirect_target(fh.read()):
                        fail(f"blog stub {rel} points at another redirect: {target}")
            continue
        if rel == "/404.html":
            continue
        stub = os.path.join(public, STUB_DIR, rel.lstrip("/"))
        if not os.path.exists(stub):
            fail(f"page {rel} has no redirect stub at {prefix}{rel.lstrip('/')}")
            continue
        with open(stub, encoding="utf-8") as fh:
            got = _redirect_target(fh.read())
        # A legacy alias page forwards to its final page; so must its stub.
        own = _redirect_target(html)
        want = strip_base(_url_path(own), base_path) if own else rel.removesuffix("index.html")
        if not got or strip_base(_url_path(got), base_path) != want:
            fail(f"stub {prefix}{rel.lstrip('/')} -> {got}, expected the page at {want}")
    return n


def check_reserved(routes: set[str]) -> None:
    for r in sorted(routes):
        for res in RESERVED:
            if r == res or r.startswith(res):
                fail(f"built {r}, but {res} belongs to another Pages site on this host")


def _check_mirrors(owner, primary, mirrors):
    # HTTP doesn't send fragments. A second link to the same file isn't a backup.
    seen = {primary.partition("#")[0]} if isinstance(primary, str) else set()
    # A missing file marker downgrades a promised copy to a page probe.
    for i, link in enumerate(mirrors):
        if not isinstance(link, dict):
            fail(f"{owner}: mirrors[{i}] must be a link record")
            continue
        url = link.get("url")
        if isinstance(url, str):
            target = url.partition("#")[0]
            if target in seen:
                fail(f"{owner}: mirrors[{i}] must be distinct from the primary and other links")
            seen.add(target)
        label = str(link.get("label", "")).strip()
        if re.match(r"^(mirror|alternate)\s*:", label, re.I) and link.get("file") is not True:
            fail(f"{owner}: mirrors[{i}] labelled '{label}' needs file: true for checksum verification")
        if "filename" in link and link.get("file") is not True:
            fail(f"{owner}: mirrors[{i}] needs file: true to declare a download filename")


def check_downloads(files_yaml) -> int:
    if not files_yaml:
        return 0
    # Hugo also lists selected map downloads, checked by _map_downloads.
    n = len(files_yaml.get("from_maps", []))
    for e in files_yaml.get("entries", []):
        n += 1
        name = e.get("name", "<unnamed>")
        sha = e.get("sha256")
        if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", sha):
            fail(f"download '{name}': sha256 must be 64 hex chars")
        if type(e.get("bytes")) is not int or e["bytes"] <= 0:
            fail(f"download '{name}': bytes must be a positive integer")
        links = e.get("mirrors", [])
        primary = e.get("primary")
        _check_mirrors(f"download '{name}'", primary, links)
        mirrors = []
        for m in links:
            if not isinstance(m, dict):
                continue
            if not isinstance(m.get("file", False), bool):
                fail(f"download '{name}': file must be a boolean")
            mirrors.append(m.get("url"))
        if not _web_url(primary) or not all(map(_web_url, mirrors)):
            fail(f"download '{name}': primary and additional links must be HTTP(S) URLs without credentials")
        elif not mirrors:
            fail(f"download '{name}': needs distinct primary and additional links")
    return n


def _server_address(address):
    if not isinstance(address, str):
        return False
    host, _, port = address.rpartition(":")
    return bool(re.fullmatch(r"[a-zA-Z0-9.-]+", host) and
                re.fullmatch(r"[0-9]{1,5}", port) and 1 <= int(port) <= 65535)


def _listing_url(server):
    url = str(server.get("listing", "")).partition("#")[0]
    if re.fullmatch(r"https?://[^/\s]+(?:/\S*)?", url):
        return url
    return None


def _web_url(url):
    return isinstance(url, str) and re.fullmatch(r"https?://[^/?#\s@]+(?:[/?#]\S*)?", url)


def check_verified(community_yaml, max_age: int) -> int:
    if not community_yaml:
        return 0
    today = dt.date.today()
    n = 0
    for key in ("places", "projects", "people", "servers"):
        for rec in community_yaml.get(key, []):
            label = rec.get("name", "<unnamed>")
            if key != "servers" and not _web_url(rec.get("url")):
                fail(f"{key}/{label}: expected an HTTP(S) URL without credentials")
            v = rec.get("verified")
            if not v:
                fail(f"{key}/{label}: missing `verified:` date")
                continue
            n += 1
            try:
                when = dt.date.fromisoformat(str(v))
            except ValueError:
                fail(f"{key}/{label}: `verified: {v}` is not an ISO date")
                continue
            age = (today - when).days
            if age < 0:
                fail(f"{key}/{label}: verification date is in the future")
            elif age > max_age:
                fail(f"{key}/{label}: last verified {age} days ago (limit {max_age})")
            if key == "projects" and ("commit" in rec or re.fullmatch(
                    r"https://github\.com/[^/]+/[^/]+/?", str(rec.get("url")))):
                try:
                    commit = dt.date.fromisoformat(str(rec.get("commit")))
                except ValueError:
                    fail(f"projects/{label}: expected a `commit:` date for the default branch")
                else:
                    if commit > when:
                        fail(f"projects/{label}: commit is newer than the verification date")
    for server in community_yaml.get("servers", []):
        label = server.get("name", "<unnamed>")
        for field in ("name", "client", "map", "region"):
            if not str(server.get(field) or "").strip():
                fail(f"servers/{label}: missing {field}")
        if server.get("game") not in ("Hexen II", "HexenWorld"):
            fail(f"servers/{label}: specify Hexen II or HexenWorld")
        if not _server_address(server.get("address")):
            fail(f"servers/{label}: expected a host:port address")
        if not _listing_url(server):
            fail(f"servers/{label}: missing public listing URL")
    return n


def _check_discord_invite(url: str, path: str) -> None:
    # Discord serves a successful landing page even for unknown invites.
    match = re.fullmatch(r"/([A-Za-z0-9_-]+)/?", path)
    if not match:
        fail(f"{url}: malformed Discord invite URL")
        return
    code = match[1]
    req = urllib.request.Request(f"https://discord.com/api/v10/invites/{code}",
                                 headers={"User-Agent": "thyrion-linkcheck"})
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            limit = 256 * 1024
            body = response.read(limit + 1)
            if len(body) > limit:
                fail(f"{url}: oversized Discord invite response")
                return
            invite = json.loads(body)
    except urllib.error.HTTPError as exc:
        exc.close()
        if exc.code == 404:
            fail(f"{url}: unknown or expired Discord invite (HTTP 404)")
        else:
            reason = "rate limited" if exc.code == 429 else "API request failed"
            fail(f"{url}: cannot verify Discord invite: {reason} (HTTP {exc.code})")
        return
    except (OSError, HTTPException) as exc:
        fail(f"{url}: cannot verify Discord invite: {type(exc).__name__}")
        return
    except ValueError:
        fail(f"{url}: invalid JSON from Discord")
        return

    guild = invite.get("guild") if isinstance(invite, dict) else None
    if not isinstance(guild, dict) or not guild.get("name") or invite.get("code") != code:
        fail(f"{url}: Discord did not return the requested server invite")
        return
    expires = invite.get("expires_at")
    if expires is not None:
        try:
            expired = dt.datetime.fromisoformat(expires) <= dt.datetime.now(dt.timezone.utc)
        except (TypeError, ValueError):
            fail(f"{url}: invalid Discord invite expiration")
            return
        if expired:
            fail(f"{url}: Discord invite expired at {expires}")


def _map_records(directory):
    """Read only the YAML front matter, not links or examples in the page body."""
    try:
        import yaml  # type: ignore
    except ImportError:
        warn(f"PyYAML not installed — skipped data checks on {directory}")
        return
    for path in sorted(Path(directory).glob("*.md")):
        if path.name == "_index.md":
            continue
        with path.open(encoding="utf-8") as fh:
            try:
                page = next(yaml.safe_load_all(fh), None)
            except yaml.YAMLError:
                fail(f"{path}: invalid YAML front matter")
                continue
        if not isinstance(page, dict):
            fail(f"{path}: expected YAML front matter")
            continue
        if page.get("draft") or not page.get("download"):
            continue
        download = page["download"]
        if not isinstance(download, dict):
            fail(f"{path}: expected a download record")
            continue
        mirrors = download.get("mirrors", [])
        if not isinstance(mirrors, list):
            fail(f"{path}: download.mirrors must be a list")
            continue
        _check_mirrors(path, download.get("primary"), mirrors)
        yield path, download


def _map_downloads(records):
    for path, download in records:
        mirrors = download.get("mirrors", [])
        exact = re.fullmatch(r"([1-9][0-9]*(?:,[0-9]{3})*) bytes", str(download.get("size", "")))
        size = int(exact[1].replace(",", "")) if exact else None
        digest = download.get("sha256")
        # Primaries default to a file; mirrors are references unless explicitly
        # marked as byte-identical copies, just like the downloads catalogue.
        for i, link in enumerate([download, *mirrors]):
            field = f"download.mirrors[{i - 1}]" if i else "download"
            if not isinstance(link, dict):
                fail(f"{path}: {field} must be a link record")
                continue
            key = "url" if i else "primary"
            url = link.get(key)
            if not _web_url(url):
                fail(f"{path}: {field}.{key} must be an HTTP(S) URL without credentials")
                continue
            direct = link.get("file", i == 0)
            if not isinstance(direct, bool):
                fail(f"{path}: {field}.file must be a boolean")
            elif not direct:
                yield url, None, None
            elif not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
                fail(f"{path}: download.sha256 must be 64 hex chars for a direct file")
                break  # All copies of this archive share the same metadata.
            elif size is None:
                fail(f"{path}: download.size must be an exact byte count, e.g. '359,696 bytes'")
                break
            else:
                yield url, digest, size


class _DirectoryLinks(HTMLParser):
    """Only follow published article links, not navigation, assets or example code."""

    def __init__(self):
        super().__init__()
        self.in_main = False
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main = True
        elif tag == "a" and self.in_main:
            href = dict(attrs).get("href") or ""
            if href.startswith(("https://", "http://")):
                if _web_url(href):
                    self.urls.add(href)
                else:
                    fail("directory link: expected an HTTP(S) URL without credentials")

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False


def _directory_links(public):
    for section in ("links", "play/get-the-game"):
        path = Path(public, section, "index.html")
        if not path.is_file():
            fail(f"missing directory: /{section}/")
            continue
        parser = _DirectoryLinks()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        if not parser.urls:
            fail(f"no outbound links found in /{section}/")
        yield from parser.urls


def _open_link(url, method):
    headers = {"User-Agent": "thyrion-linkcheck"}
    request = urllib.request.Request(url, method=method, headers=headers)
    try:
        return urllib.request.urlopen(request, timeout=30)
    except urllib.error.HTTPError as exc:
        if method != "HEAD" or exc.code not in (403, 405, 500, 501):
            raise
        exc.close()
    # Some hosts refuse HEAD on every path, or error while rendering it
    # (PalmDB). Check the actual GET status before declaring the link dead.
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30)


def _check_hexenwail_release(files_yaml):
    # Old release URLs still work and still hash correctly. Check the tag
    # and platform as well, without following a moving URL for the download.
    api = "https://api.github.com/repos/hexenwail/hexenwail/releases/latest"
    try:
        with _open_link(api, "GET") as response:
            release = json.loads(response.read(256 * 1024))
    except urllib.error.HTTPError as exc:
        exc.close()
        fail(f"{api}: cannot verify latest release (HTTP {exc.code})")
        return
    except (OSError, HTTPException, ValueError) as exc:
        fail(f"{api}: cannot verify latest release: {type(exc).__name__}")
        return

    tag = release.get("tag_name") if isinstance(release, dict) else None
    if not tag or not release.get("html_url") or not isinstance(release.get("assets"), list):
        fail(f"{api}: missing release tag, page or assets")
        return
    assets = {a["name"]: a for a in release["assets"]
              if isinstance(a, dict) and isinstance(a.get("name"), str)}
    manifest = assets.get("SHA256SUMS", {}).get("browser_download_url")
    if not manifest:
        fail(f"{api}: release {tag} is missing SHA256SUMS")
        return
    entries = {e.get("id"): e for e in files_yaml.get("entries", [])}
    packages = {
        "hexenwail": "-windows-x86_64.zip",
        "hexenwail-linux": "-linux-x86_64.zip",
        "hexenwail-appimage": "-x86_64.AppImage",
        "hexenwail-flatpak": ".flatpak",
    }
    expected = {}
    for key, suffix in packages.items():
        name = f"hexenwail-{tag}{suffix}"
        asset = assets.get(name)
        entry = entries.get(key)
        if not asset:
            fail(f"{api}: release {tag} is missing {name}")
        elif (not entry or entry.get("version") != tag or
              entry.get("primary") != asset.get("browser_download_url")):
            fail(f"data/files.yaml: {key} must point to the latest release, {name}")
        elif not {release["html_url"], manifest} <= {m.get("url") for m in entry.get("mirrors", [])}:
            fail(f"data/files.yaml: {key} needs the release page and SHA256SUMS for {tag}")
        elif (entry.get("bytes") != asset.get("size") or
              asset.get("digest") != "sha256:" + str(entry.get("sha256")).lower()):
            fail(f"data/files.yaml: byte count or SHA-256 differs from GitHub for {name}")
        else:
            expected[name] = entry["sha256"].lower()
    if len(expected) == len(packages):
        return manifest, expected


def _expected_site_sums(files_yaml, records):
    expected = {}

    def include(entry):
        primary = entry.get("primary")
        digest = entry.get("sha256")
        if not _web_url(primary) or not isinstance(digest, str):
            fail("direct download needs a public HTTP(S) URL and SHA-256")
            return
        record(entry.get("filename") or posixpath.basename(unquote(urlsplit(primary).path)), digest)
        for link in entry.get("mirrors", []):
            if isinstance(link, dict) and link.get("file") is True and "filename" in link:
                record(link["filename"], digest)

    def record(name, digest):
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.+ -]*", name):
            fail("expected a plain download filename")
        elif name in expected and expected[name] != digest.lower():
            fail(f"{name}: conflicting SHA-256 checksums")
        else:
            expected[name] = digest.lower()

    for entry in files_yaml.get("entries", []):
        include(entry)
    for _, entry in records:
        if entry.get("file", True) is True:
            include(entry)
    return expected


def _check_site_sums(public, expected):
    path = Path(public) / "files/sha256sums.txt"
    try:
        with path.open("rb") as fh:
            return _check_sums(path, fh, expected or {}, exact=expected is not None)
    except OSError as exc:
        fail(f"{path}: {exc.strerror}")


def _check_sums(url, response, expected, *, exact=False):
    # Check the file a player uses with sha256sum -c, not just its URL.
    limit = 64 * 1024
    body = response.read(limit + 1)
    if len(body) > limit:
        fail(f"{url}: checksum list exceeds {limit} bytes")
        return
    sums = {}
    for n, line in enumerate(body.decode("utf-8", "replace").splitlines(), 1):
        if not line:
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64}) [ *](.+)", line)
        if not match:
            fail(f"{url}:{n}: invalid checksum line")
            return
        digest, name = match.groups()
        if name in sums:
            fail(f"{url}:{n}: duplicate checksum for {name}")
            return
        sums[name] = digest.lower()
    if exact:
        for name in sorted(sums.keys() - expected.keys()):
            fail(f"{url}: unexpected checksum for {name}")
    for name, digest in expected.items():
        if name not in sums:
            fail(f"{url}: missing checksum for {name}")
        elif sums[name] != digest:
            fail(f"{url}: incorrect SHA-256 for {name}")
    return sums


def _check_server_list(url, response, servers):
    # A login page or proxy error isn't evidence that a server disappeared.
    data = response.read(262145)
    addresses = {line.strip().lower() for line in data.decode("ascii", "replace").splitlines()
                 if line.strip()}
    if len(data) > 262144 or not addresses or not all(map(_server_address, addresses)):
        fail(f"{url}: cannot verify servers; expected a plain-text list of host:port addresses")
        return
    for server in servers:
        address = server["address"]
        if address.lower() not in addresses:
            fail(f"{url}: {server.get('name', '<unnamed>')} ({address}) not advertised; recheck the listing and join")


def _collect_links(community_yaml, files_yaml, map_downloads, directory_links=()):
    """Resolve shared URLs and validate their file metadata even in offline CI."""
    urls = {}
    downloads = {}
    listings = {}

    def add(url, digest=None, size=None, *, get=False):
        # Fragments aren't sent over HTTP and can contain client-side keys.
        url = url.partition("#")[0]
        if get or digest is not None:
            urls[url] = "GET"
        else:
            urls.setdefault(url, "HEAD")
        if digest is None:
            return
        digest = digest.lower()
        if url in downloads:
            old_digest, old_size = downloads[url]
            if digest != old_digest or size != old_size:
                fail(f"conflicting SHA-256 or byte counts for {url}")
                return
        downloads[url] = digest, size

    for url in directory_links:
        add(url)
    for key in ("places", "projects", "people", "servers"):
        for rec in (community_yaml or {}).get(key, []):
            if _web_url(rec.get("url")):
                add(rec["url"])
            if key == "servers" and _server_address(rec.get("address")):
                url = _listing_url(rec)
                if url:
                    add(url, get=True)
                    listings.setdefault(url, []).append(rec)
    for e in (files_yaml or {}).get("entries", []):
        digest, size = e.get("sha256"), e.get("bytes")
        for link in [{"url": e.get("primary"), "file": True}, *e.get("mirrors", [])]:
            if not isinstance(link, dict):
                continue
            url = link.get("url")
            if not _web_url(url):
                continue  # check_downloads already reports invalid entries
            if link.get("file") is True and isinstance(digest, str) and type(size) is int and size > 0:
                add(url, digest, size)
            else:
                add(url)
    # Some landing pages (e.g. MEGA) never answer HEAD. Open them with GET
    # like a browser, but read the body only for an actual file.
    for url, digest, size in map_downloads:
        add(url, digest, size, get=True)
    return urls, downloads, listings


def check_external(community_yaml, files_yaml, map_downloads=(), *, release_sums=None,
                   directory_links=()) -> int:
    urls, downloads, listings = _collect_links(community_yaml, files_yaml, map_downloads, directory_links)
    if release_sums:
        manifest, expected = release_sums
        manifest = manifest.partition("#")[0]
        urls[manifest] = "GET"
    for u in sorted(urls):
        if "EXAMPLE" in u and u not in downloads:
            warn(f"placeholder URL still present: {u}")
            continue
        if u not in downloads:
            parts = urlsplit(u)
            if parts.hostname == "discord.gg":
                _check_discord_invite(u, parts.path)
                continue
            if parts.hostname == "discord.com" and parts.path.startswith("/invite/"):
                _check_discord_invite(u, parts.path.removeprefix("/invite"))
                continue
        # A 200 response can be a landing page, or a newer build under the
        # same filename. Landing pages do not promise a particular file.
        method = urls[u]
        try:
            with _open_link(u, method) as response:
                if release_sums and u == manifest:
                    if u in downloads or u in listings:
                        fail(f"{u}: checksum list cannot also be a download or server list")
                    else:
                        _check_sums(u, response, expected)
                    continue
                if u in listings and u in downloads:
                    fail(f"{u}: a server list cannot also be a file download")
                    continue
                if u in listings:
                    _check_server_list(u, response, listings[u])
                elif u in downloads:
                    digest, size = downloads[u]
                    h = hashlib.sha256()
                    received = 0
                    # Stop at the first extra byte, even without Content-Length.
                    limit = size + 1
                    while received < limit and (chunk := response.read(min(131072, limit - received))):
                        received += len(chunk)
                        h.update(chunk)
                    if received != size:
                        qualifier = "at least " if received > size else ""
                        fail(f"{u}: expected {size} bytes, received {qualifier}{received}")
                    elif h.hexdigest() != digest:
                        fail(f"{u}: expected SHA-256 {digest}, received {h.hexdigest()}")
        except urllib.error.HTTPError as exc:
            exc.close()
            if method == "HEAD" and exc.code == 403:
                warn(f"{u} -> HTTP 403 on GET after HEAD refused; verify manually")
            else:
                fail(f"dead outbound link: {u} -> HTTP {exc.code}")
        except (OSError, HTTPException) as exc:
            fail(f"dead outbound link: {u} -> {type(exc).__name__}")
    return len(urls)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", default="public")
    ap.add_argument("--max-age", type=int, default=180)
    ap.add_argument("--external", action="store_true")
    ap.add_argument("--base-url", help="Hugo's HTTPS baseURL, including any subdirectory (default: hugo.toml)")
    args = ap.parse_args()

    if not args.base_url:
        with open("hugo.toml", "rb") as config:
            args.base_url = tomllib.load(config)["baseURL"]
    try:
        base = _site_base(args.base_url)
    except ValueError as exc:
        ap.error(str(exc))

    if not os.path.isdir(args.public):
        print(f"error: {args.public}/ not found — run `hugo` first", file=sys.stderr)
        return 2

    routes = build_route_set(args.public)
    n_redir = check_redirects(args.public, routes, base.path)
    n_stubs = check_blog_stubs(args.public, routes, base.path)
    check_reserved(routes)

    files_yaml = load_yaml("data/files.yaml") if os.path.exists("data/files.yaml") else None
    community_yaml = load_yaml("data/community.yaml") if os.path.exists("data/community.yaml") else None
    oldlinks_yaml = load_yaml("data/oldlinks.yaml") if os.path.exists("data/oldlinks.yaml") else None

    n_alias = check_aliases(args.public, oldlinks_yaml, base.path)
    n_dl = check_downloads(files_yaml)
    records = list(_map_records("content/maps"))
    expected_sums = _expected_site_sums(files_yaml, records) if files_yaml else None
    n_links = check_internal_links(args.public, routes, base, expected_sums)
    n_ver = check_verified(community_yaml, args.max_age)
    n_ext = 0
    if args.external:
        release_sums = _check_hexenwail_release(files_yaml) if files_yaml else None
        n_ext = int(bool(files_yaml))  # latest-release API
        n_ext += check_external(community_yaml, files_yaml, _map_downloads(records),
                                release_sums=release_sums, directory_links=_directory_links(args.public))
    else:
        _collect_links(None, files_yaml, _map_downloads(records))

    print(f"routes:            {len(routes)}")
    print(f"internal links:    {n_links}")
    print(f"redirect rules:    {n_redir}")
    print(f"/{STUB_DIR}/ stubs:       {n_stubs}")
    print(f"legacy aliases:    {n_alias}")
    print(f"downloads:         {n_dl}")
    print(f"verified records:  {n_ver} (max age {args.max_age}d)")
    if args.external:
        print(f"outbound checked:  {n_ext}")

    for w in warns:
        print(f"WARN  {w}")
    for f in fails:
        print(f"FAIL  {f}")

    if fails:
        print(f"\n{len(fails)} failure(s).")
        return 1
    print(f"\nOK — {len(warns)} warning(s), no failures.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
