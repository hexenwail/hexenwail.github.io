#!/usr/bin/env python3
"""Validate every feed and sitemap in the built site, offline.

Checks each .xml file under --public by its root element:

  RSS 2.0 (<rss>)      channel has title, link, description; every item has a
                       title or description, a link, and, if present, a
                       pubDate in RFC 822 form; guids are unique.
  Atom (<feed>)        feed has id, title, updated; every entry has id, title,
                       updated and a link; ids are unique; dates are RFC 3339.
  Sitemap (<urlset>)   every <url> has a <loc>; no loc appears twice.

Any other root, or a file that is not well-formed XML, is a failure.  Standard
library only, so it runs wherever check-links.py does.

Exit status: 0 when clean, 1 on any failure, 2 when --public is missing.
"""
from __future__ import annotations

import argparse
import email.utils
import os
import sys
import xml.etree.ElementTree as ET
from datetime import datetime

ATOM = "{http://www.w3.org/2005/Atom}"
SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

fails: list[str] = []


def fail(path: str, msg: str) -> None:
    fails.append(f"{path}: {msg}")


def text(el, tag: str) -> str:
    child = el.find(tag)
    return (child.text or "").strip() if child is not None else ""


def rfc3339_ok(s: str) -> bool:
    try:
        datetime.fromisoformat(s.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def check_rss(path: str, root) -> int:
    if root.get("version") != "2.0":
        fail(path, f"rss version is {root.get('version')!r}, expected '2.0'")
    channel = root.find("channel")
    if channel is None:
        fail(path, "rss has no <channel>")
        return 0
    for tag in ("title", "link", "description"):
        if not text(channel, tag):
            fail(path, f"channel has no <{tag}>")
    guids: set[str] = set()
    items = channel.findall("item")
    for i, item in enumerate(items, 1):
        where = f"item {i} ({text(item, 'title') or 'untitled'})"
        if not (text(item, "title") or text(item, "description")):
            fail(path, f"{where}: needs a title or a description")
        if not text(item, "link"):
            fail(path, f"{where}: no <link>")
        pub = text(item, "pubDate")
        if pub and email.utils.parsedate_tz(pub) is None:
            fail(path, f"{where}: pubDate {pub!r} is not RFC 822")
        guid = text(item, "guid")
        if guid:
            if guid in guids:
                fail(path, f"{where}: duplicate guid {guid}")
            guids.add(guid)
    return len(items)


def check_atom(path: str, root) -> int:
    for tag in ("id", "title", "updated"):
        if not text(root, ATOM + tag):
            fail(path, f"feed has no <{tag}>")
    upd = text(root, ATOM + "updated")
    if upd and not rfc3339_ok(upd):
        fail(path, f"feed updated {upd!r} is not RFC 3339")
    ids: set[str] = set()
    entries = root.findall(ATOM + "entry")
    for i, entry in enumerate(entries, 1):
        where = f"entry {i} ({text(entry, ATOM + 'title') or 'untitled'})"
        for tag in ("id", "title", "updated"):
            if not text(entry, ATOM + tag):
                fail(path, f"{where}: no <{tag}>")
        upd = text(entry, ATOM + "updated")
        if upd and not rfc3339_ok(upd):
            fail(path, f"{where}: updated {upd!r} is not RFC 3339")
        if entry.find(ATOM + "link") is None:
            fail(path, f"{where}: no <link>")
        eid = text(entry, ATOM + "id")
        if eid:
            if eid in ids:
                fail(path, f"{where}: duplicate id {eid}")
            ids.add(eid)
    return len(entries)


def check_sitemap(path: str, root) -> int:
    locs: set[str] = set()
    urls = root.findall(SITEMAP + "url")
    for i, url in enumerate(urls, 1):
        loc = text(url, SITEMAP + "loc")
        if not loc:
            fail(path, f"url {i}: no <loc>")
        elif loc in locs:
            fail(path, f"url {i}: duplicate loc {loc}")
        locs.add(loc)
    return len(urls)


def check_file(path: str) -> tuple[str, int]:
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        fail(path, f"not well-formed XML: {e}")
        return "broken", 0
    if root.tag == "rss":
        return "rss", check_rss(path, root)
    if root.tag == ATOM + "feed":
        return "atom", check_atom(path, root)
    if root.tag == SITEMAP + "urlset":
        return "sitemap", check_sitemap(path, root)
    fail(path, f"unrecognised root element {root.tag}")
    return "unknown", 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--public", default="public")
    args = ap.parse_args(argv)
    if not os.path.isdir(args.public):
        print(f"error: {args.public}/ not found; run `hugo` first", file=sys.stderr)
        return 2

    counts: dict[str, int] = {}
    entries = 0
    for dirpath, _, files in os.walk(args.public):
        for name in sorted(files):
            if name.endswith(".xml"):
                kind, n = check_file(os.path.join(dirpath, name))
                counts[kind] = counts.get(kind, 0) + 1
                entries += n

    summary = ", ".join(f"{v} {k}" for k, v in sorted(counts.items())) or "none"
    print(f"xml files:         {sum(counts.values())} ({summary})")
    print(f"items/entries/urls: {entries}")
    for f in fails:
        print(f"FAIL  {f}")
    if fails:
        print(f"\n{len(fails)} failure(s).")
        return 1
    print("\nOK: feeds and sitemap valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
