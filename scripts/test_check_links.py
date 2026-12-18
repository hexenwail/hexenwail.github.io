#!/usr/bin/env python3
"""Tests for check-links.py's site, metadata and outbound checks.

Run: python3 scripts/test_check_links.py
"""
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
import importlib.util
from io import BytesIO
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check_links", os.path.join(HERE, "check-links.py"))
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

HOST = "https://hexenwail.github.io"
PAGE = "<p>page</p>"


def document(name, body, base=""):
    url = HOST + base + "/" + name.removesuffix("index.html")
    return f"""<!DOCTYPE html><html><head><title>News</title>
        <link rel="canonical" href="{url}">
        <meta name="description" content="New releases">
        <meta property="og:title" content="News">
        <meta property="og:description" content="New releases">
        <meta property="og:type" content="website">
        <meta property="og:url" content="{url}">
        <meta property="og:image" content="{HOST}{base}/card.jpg">
        <meta property="og:image:alt" content="Hexen II">
        <meta name="twitter:card" content="summary">
        </head><body>{body}</body></html>"""


def redirect(target: str, script: bool = True) -> str:
    js = f'<script>location.replace("{target}" + location.hash);</script>' if script else ""
    return (
        f'<!DOCTYPE html><html><head><link rel="canonical" href="{target}">'
        f'<meta name="robots" content="noindex">'
        f'<meta http-equiv="refresh" content="0; url={target}">{js}</head></html>'
    )


def good_site(base="") -> dict[str, str]:
    """A home page, a section page, a legacy alias page and their stubs."""
    return {
        "card.jpg": "image",
        "index.html": PAGE,
        "news/index.html": PAGE,
        "moved/walk/index.html": PAGE,
        "walk/index.html": redirect(f"{HOST}{base}/moved/walk/", script=False),
        "404.html": PAGE,
        "blog/index.html": redirect(f"{HOST}{base}/"),
        "blog/news/index.html": redirect(f"{HOST}{base}/news/"),
        "blog/moved/walk/index.html": redirect(f"{HOST}{base}/moved/walk/"),
        "blog/walk/index.html": redirect(f"{HOST}{base}/moved/walk/"),
    }


def run(files: dict[str, str], base_path: str = "") -> list[str]:
    cl.fails.clear()
    cl.warns.clear()
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            if name.endswith(".html") and not body.startswith("<!DOCTYPE"):
                body = document(name, body, base_path)
            p = os.path.join(d, name)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                f.write(body)
        routes = cl.build_route_set(d)
        cl.check_internal_links(d, routes, cl._site_base(HOST + base_path + "/"))
        if "_redirects" in files:
            cl.check_redirects(d, routes, base_path)
        cl.check_blog_stubs(d, routes, base_path)
        cl.check_reserved(routes)
    return list(cl.fails)


class InternalLinks(unittest.TestCase):
    def test_project_files_and_directory_redirect(self):
        site = good_site("/sub")
        site["news/index.html"] = (
            '<a href="room.wad">Textures</a><a href="/sub/room.map">Map</a>'
            '<a href="/sub/news">News</a>')
        site["news/room.wad"] = site["room.map"] = "data"
        self.assertEqual(run(site, "/sub"), [])
        del site["news/room.wad"]
        fails = run(site, "/sub")
        self.assertEqual(len(fails), 1, fails)
        self.assertIn("/news/room.wad", fails[0])

    def test_fragments_are_scoped_to_the_destination(self):
        site = good_site("/sub")
        site["index.html"] = (
            '<a href="/sub/news?year=1#caf%C3%A9">Article</a>'
            '<h2 id="here">Home</h2><a href="#here">Here</a>')
        site["news/index.html"] = (
            "<h2 id='café'>News</h2><!-- <a href='#gone'> -->"
            '<script>const snippet = `<a href="#missing">`;</script>')
        self.assertEqual(run(site, "/sub"), [])
        site["news/index.html"] += '<a href="#here">Not here</a><a href="../#café">Old</a>'
        fails = run(site, "/sub")
        self.assertEqual(len(fails), 2, fails)
        self.assertTrue(any("no #here in /news/index.html" in f for f in fails))
        self.assertTrue(any("no #café in /index.html" in f for f in fails))

    def test_absolute_links_follow_the_published_host_and_subdirectory(self):
        site = good_site("/sub")
        site["news/index.html"] = '<h2 id="café">News</h2>'
        site["index.html"] = (
            f'<a href="{HOST}/sub/news/?year=1#caf%C3%A9">News</a>'
            f'<a href="{HOST}/hexenwail/">Browser game</a>'
            f'<a href="{HOST}.example.org/elsewhere/">Elsewhere</a>')
        self.assertEqual(run(site, "/sub"), [])
        for href in ("//hexenwail.github.io/sub/news/#gone", HOST + "/sub/missing/",
                     HOST + "/news/", "/news/", "../news/", HOST + "/sub/hexenwail-notes/"):
            with self.subTest(href=href):
                site["index.html"] = f'<a href="{href}">Link</a>'
                self.assertTrue(any(href in f for f in run(site, "/sub")))

    def test_absolute_assets_count_once_and_missing_images_fail(self):
        site = good_site()
        site["index.html"] = (f'<script src="{HOST}/app.js"></script>'
                              f'<script src="{HOST}/app.js?cache=1"></script>'
                              f'<img src="{HOST}/gone.jpg" width="2" height="2">')
        site["app.js"] = " " * cl.PAGE_BUDGET
        fails = run(site)
        size = cl.PAGE_BUDGET + len(document("index.html", site["index.html"]).encode())
        self.assertTrue(any(f"{size} bytes" in f for f in fails), fails)
        self.assertTrue(any("gone.jpg" in f for f in fails), fails)

    def test_images_reserve_space_and_content_loads_lazily(self):
        site = good_site()
        site["shot.jpg"] = site["logo.jpg"] = "image"
        logo = '<img src="/logo.jpg" width="174" height="61">'
        shot = '<img src="/shot.jpg" loading="lazy" width="1600" height="900">'
        site["news/index.html"] = f"{logo}<main>{shot}</main>{logo}"
        self.assertEqual(run(site), [])
        for change in ('height="0"', 'height="90%"', 'height', ''):
            with self.subTest(height=change):
                site["news/index.html"] = shot.replace('height="900"', change)
                self.assertIn("shot.jpg needs positive image width and height", run(site)[0])
        for change in ('loading="eager"', ''):
            with self.subTest(loading=change):
                site["news/index.html"] = "<main>" + shot.replace('loading="lazy"', change) + "</main>"
                self.assertIn('/news/index.html: /shot.jpg needs loading="lazy"', run(site)[0])

    def test_budget_counts_bytes_and_local_dependencies_once_not_images(self):
        site = good_site()
        page = ('<link rel="stylesheet" href="../main.css?v=2">'
                '<link href="../main.css" rel="stylesheet">'
                '<script src="/app.js"></script><img src="big.jpg" width="800" height="600">é')
        site["news/index.html"] = page
        site["news/big.jpg"] = "x" * cl.PAGE_BUDGET
        site["main.css"] = " " * 100
        size = len(document("news/index.html", page).encode())
        site["app.js"] = " " * (cl.PAGE_BUDGET - size - 100)
        self.assertEqual(run(site), [])
        site["main.css"] += " "
        del site["news/big.jpg"]
        fails = run(site)
        self.assertEqual(len(fails), 2, fails)
        self.assertTrue(any("/news/big.jpg" in f for f in fails))
        self.assertTrue(any("/news/index.html: 200001 bytes" in f for f in fails))


class LinkPreviews(unittest.TestCase):
    def test_cards_must_resolve_under_the_public_base(self):
        site = good_site("/sub")
        name = "news/index.html"
        page = document(name, PAGE, "/sub")
        site[name] = page
        self.assertEqual(run(site, "/sub"), [])
        for url in ("/sub/card.jpg", HOST + "/card.jpg", HOST + "/sub/gone.jpg",
                    HOST + "/sub/news/index.html", "https://elsewhere.test/sub/card.jpg", "https://[bad"):
            with self.subTest(url=url):
                site[name] = page.replace(HOST + "/sub/card.jpg", url)
                self.assertTrue(any("/news/index.html:" in msg for msg in run(site, "/sub")))

    def test_canonical_and_social_url_identify_this_page(self):
        site = good_site()
        name = "news/index.html"
        page = document(name, PAGE)
        site[name] = page.replace(HOST + "/news/", HOST + "/")
        self.assertIn("canonical URL", run(site)[0])
        site[name] = page.replace('content="' + HOST + '/news/"', 'content="' + HOST + '/"')
        self.assertIn("og:url", run(site)[0])

    def test_matching_preview_on_the_wrong_host_is_not_this_page(self):
        site = good_site()
        name = "news/index.html"
        site[name] = document(name, PAGE).replace(HOST, "https://staging.example.org")
        self.assertTrue(any("canonical URL" in f for f in run(site)))

    def test_body_examples_cannot_supply_missing_metadata(self):
        site = good_site()
        name = "news/index.html"
        for key in ("og:title", "og:type", "og:description", "description", "og:image:alt", "twitter:card"):
            with self.subTest(key=key):
                page = document(name, PAGE).replace(f'"{key}"', '"unused"')
                site[name] = page.replace(PAGE, f'<meta property="{key}" content="example">')
                self.assertIn(key, run(site)[0])


class SearchLinks(unittest.TestCase):
    def test_results_resolve_from_the_index_in_each_build(self):
        docs = json.dumps({"docs": [
            {"u": "./"}, {"u": "news/"}, {"u": "news/?year=1#caf%C3%A9"},
            {"u": "./news#A+B"},
        ]})
        for base, index in [("", "/search-index.json"), ("", "../search-index.json"),
                            ("/sub", "/sub/search-index.json")]:
            with self.subTest(index=index):
                site = good_site(base)
                site["news/index.html"] = '<h2 id="café">News</h2><h3 id="A+B">Details</h3>'
                site["search-index.json"] = docs
                site["search/index.html"] = f'<a href="{index}" hidden></a>'
                site["blog/search/index.html"] = redirect(f"{HOST}{base}/search/")
                self.assertEqual(run(site, base), [])

    def test_missing_pages_and_wrong_or_empty_fragments(self):
        site = good_site()
        site["index.html"] = '<h2 id="home">Home</h2>'
        site["search-index.json"] = json.dumps({"docs": [
            {"u": "gone/"}, {"u": "news/#home"}, {"u": "news/#"}, {"u": "search-index.json"},
        ]})
        fails = run(site)
        self.assertEqual(len(fails), 4, fails)
        self.assertTrue(all("search-index.json" in f for f in fails))
        for msg in ("gone/", "no #home in /news/index.html", "empty fragment", "no HTML page at /search-index.json"):
            self.assertTrue(any(msg in f for f in fails), fails)

    def test_duplicate_destination_after_url_resolution(self):
        site = good_site()
        site["news/index.html"] = '<h2 id="café">News</h2>'
        site["search-index.json"] = json.dumps({"docs": [
            {"u": "news/#café"}, {"u": "./news/index.html#caf%C3%A9"},
        ]})
        fails = run(site)
        self.assertEqual(len(fails), 1, fails)
        self.assertIn("duplicate search result", fails[0])

    def test_result_must_stay_under_the_index_directory(self):
        site = good_site("/sub")
        for href in ("https://example.org/news/", "//example.org/news/", "javascript:alert(1)",
                     "/news/", "../news/", "%2e%2e/news/", r"\\example.org\news", "#top"):
            with self.subTest(href=href):
                site["search-index.json"] = json.dumps({"docs": [{"u": href}]})
                fails = run(site, "/sub")
                self.assertEqual(len(fails), 1, fails)
                self.assertIn("index-relative", fails[0])

    def test_malformed_index_or_result(self):
        site = good_site()
        for body in ("{", "null", "{}", '{"docs":{}}', '{"docs":[]}', '{"docs":[null]}',
                     '{"docs":[{}]}', '{"docs":[{"u":5}]}', '{"docs":[{"u":" "}]}',
                     '{"docs":[{"u":"//[bad"}]}'):
            with self.subTest(body=body):
                site["search-index.json"] = body
                fails = run(site)
                self.assertEqual(len(fails), 1, fails)
                self.assertIn("search-index.json", fails[0])

    def test_checksum_names_and_digests_share_a_download_result(self):
        site = good_site()
        digest = "ab" * 32
        other = "cd" * 32
        site["files/sha256sums.txt"] = (
            f"{digest}  Game.zip\n{digest}  Old Game.zip\n{digest}  Pack.zip\n{other}  Map+1.zip\n")
        docs = [
            {"u": "news/", "s": "files", "d": "Game.zip / Old Game.zip", "x": f"engine sha256:{digest}"},
            {"u": "moved/walk/", "s": "maps", "x": f"author\npack.zip\nsha256:{digest}\nreadme"},
            {"u": "./", "s": "maps", "x": f"map+1.zip\nsha256:{other}"},
        ]
        site["search-index.json"] = json.dumps({"docs": docs})
        self.assertEqual(run(site), [])

        # The right digest in another record doesn't help a combined query.
        docs[1]["x"] = f"pack.zip\nsha256:{other}"
        site["search-index.json"] = json.dumps({"docs": docs})
        fails = run(site)
        self.assertEqual(len(fails), 1, fails)
        self.assertIn("Pack.zip", fails[0])
        self.assertIn(f"sha256:{digest}", fails[0])

    def test_checksum_requires_exact_search_metadata(self):
        site = good_site()
        digest = "a" * 64
        site["files/sha256sums.txt"] = f"{digest}  map.zip\n"
        for doc in [
            {"s": "maps", "x": f"map.zip\n{digest}"},
            {"s": "maps", "x": f"map.zip\nsha256:{digest}0"},
            {"s": "maps", "x": f"old map.zip\nsha256:{digest}"},
            {"s": "files", "d": "map.zip.bak", "x": f"sha256:{digest}"},
            {"s": "news", "x": f"map.zip\nsha256:{digest}"},
            {"s": "maps", "t": "map.zip", "b": f"sha256:{digest}"},
        ]:
            with self.subTest(doc=doc):
                site["search-index.json"] = json.dumps({"docs": [dict(doc, u="news/")]})
                fails = run(site)
                self.assertEqual(len(fails), 1, fails)
                self.assertIn("map.zip", fails[0])
                self.assertIn(f"sha256:{digest}", fails[0])


class BlogStubs(unittest.TestCase):
    def test_good_site_passes(self):
        self.assertEqual(run(good_site()), [])

    def test_page_without_stub(self):
        site = good_site()
        del site["blog/news/index.html"]
        fails = run(site)
        self.assertTrue(any("/news/index.html has no redirect stub" in f for f in fails), fails)

    def test_stub_pointing_at_wrong_page(self):
        site = good_site()
        site["blog/news/index.html"] = redirect(f"{HOST}/")
        fails = run(site)
        self.assertTrue(any("expected the page at /news/" in f for f in fails), fails)

    def test_stub_pointing_at_missing_page(self):
        site = good_site()
        site["blog/gone/index.html"] = redirect(f"{HOST}/gone/")
        fails = run(site)
        self.assertTrue(any("does not exist" in f for f in fails), fails)

    def test_stub_pointing_at_another_redirect(self):
        # The alias stub must skip the alias page and go straight to the target.
        site = good_site()
        site["blog/walk/index.html"] = redirect(f"{HOST}/walk/")
        fails = run(site)
        self.assertTrue(any("points at another redirect" in f for f in fails), fails)

    def test_stub_pointing_back_into_blog(self):
        site = good_site()
        site["blog/news/index.html"] = redirect(f"{HOST}/blog/")
        fails = run(site)
        self.assertTrue(any("points back into /blog/" in f for f in fails), fails)

    def test_stub_without_script(self):
        site = good_site()
        site["blog/news/index.html"] = redirect(f"{HOST}/news/", script=False)
        fails = run(site)
        self.assertTrue(any("location.replace" in f for f in fails), fails)

    def test_stub_canonical_disagrees_with_refresh(self):
        site = good_site()
        site["blog/news/index.html"] = redirect(f"{HOST}/news/").replace(
            'rel="canonical" href="https://hexenwail.github.io/news/"',
            'rel="canonical" href="https://hexenwail.github.io/"',
        )
        fails = run(site)
        self.assertTrue(any("same URL" in f for f in fails), fails)

    def test_redirects_cannot_silently_leave_the_site(self):
        for name, dest in (("walk/index.html", "/moved/walk/"), ("blog/news/index.html", "/news/")):
            site = good_site()
            site[name] = redirect("https://elsewhere.test" + dest)
            self.assertTrue(any(name in f for f in run(site)), name)

    def test_server_rules_require_a_local_destination_under_the_base(self):
        site = good_site("/sub")
        site["_redirects"] = "/old/ /sub/news/ 301"
        self.assertEqual(run(site, "/sub"), [])
        for url in ("https://elsewhere.test/sub/news/", "//elsewhere.test/sub/news/", "/news/"):
            site["_redirects"] = f"/old/ {url} 301"
            self.assertTrue(any("_redirects" in f for f in run(site, "/sub")), url)

    def test_subdirectory_build(self):
        site = {
            "card.jpg": "image",
            "index.html": PAGE,
            "news/index.html": PAGE,
            "blog/index.html": redirect(f"{HOST}/sub/"),
            "blog/news/index.html": redirect(f"{HOST}/sub/news/"),
        }
        self.assertEqual(run(site, base_path="/sub"), [])


class LegacyBookmarks(unittest.TestCase):
    def test_replacement_and_archived_chapter_under_a_subdirectory(self):
        cl.fails.clear()
        self.addCleanup(cl.fails.clear)
        records = [{"host": "old.org", "from": "/team.html", "to": "/maps/team/"},
                   {"host": "old.org", "from": "/walk/", "chapters": [{"file": "cloud.html"}]}]
        with tempfile.TemporaryDirectory() as d:
            for path, target in (("team.html", "maps/team/"), ("moved/old.org/team/index.html", "maps/team/"),
                                 ("walk/index.html", "moved/#walk"), ("walk/cloud.html", "moved/#walk"),
                                 ("moved/old.org/walk/index.html", "moved/#walk")):
                file = Path(d, path)
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(redirect(f"{HOST}/sub/{target}"))
            cl.check_aliases(d, records, "/sub")
            self.assertEqual(cl.fails, [])
            Path(d, "team.html").write_text(redirect(f"{HOST}/sub/maps/"))
            Path(d, "walk/cloud.html").unlink()
            Path(d, "walk/index.html").write_text(redirect(f"{HOST}/sub/moved/#skins"))
            cl.check_aliases(d, records, "/sub")
            self.assertEqual(len(cl.fails), 3)
            self.assertTrue(any("cloud.html" in msg for msg in cl.fails))
            self.assertTrue(any("expected /maps/team/" in msg for msg in cl.fails))
            self.assertTrue(any("expected /moved/#walk" in msg for msg in cl.fails))


class Reserved(unittest.TestCase):
    def test_hexenwail_path_is_refused(self):
        site = good_site()
        site["hexenwail/index.html"] = PAGE
        site["blog/hexenwail/index.html"] = redirect(f"{HOST}/hexenwail/")
        fails = run(site)
        self.assertTrue(any("/hexenwail/ belongs to another Pages site" in f for f in fails), fails)

    def test_similar_name_is_fine(self):
        site = good_site()
        site["hexenwail-notes/index.html"] = PAGE
        site["blog/hexenwail-notes/index.html"] = redirect(f"{HOST}/hexenwail-notes/")
        self.assertEqual(run(site), [])


class Downloads(unittest.TestCase):
    def setUp(self):
        cl.fails.clear()
        self.addCleanup(cl.fails.clear)
        self.entry = dict(name="Engine", bytes=7, sha256="aB12" * 16, primary=HOST + "/game.zip",
                          mirrors=[{"url": HOST + "/releases/"}])

    def check(self, **changes):
        cl.fails.clear()
        cl.check_downloads({"entries": [self.entry | changes]})
        return cl.fails

    def test_release_page_on_same_host_is_distinct(self):
        self.assertEqual(self.check(), [])

    def test_download_requires_numeric_size_and_boolean_file_marker(self):
        for invalid in (None, 0, -1, "7", True):
            with self.subTest(invalid=invalid):
                self.assertIn("bytes", self.check(bytes=invalid)[0])
        self.assertIn("boolean", self.check(mirrors=[{"url": HOST + "/copy", "file": "true"}])[0])

    def test_advertised_mirrors_cannot_be_checked_as_pages(self):
        for label in ("Mirror: archive", "Alternate: snapshot"):
            copy = {"url": HOST + "/backup", "label": label}
            with self.subTest(label=label):
                self.assertIn("file: true", self.check(mirrors=[copy])[0])
                self.assertIn("file: true", self.check(mirrors=[copy | {"file": False}])[0])
                self.assertEqual(self.check(mirrors=[copy | {"file": True}]), [])

    def test_rejects_private_catalogue_links_before_fetching(self):
        link = {"url": "https://user@example.org/copy", "file": True}
        self.assertIn("without credentials", self.check(mirrors=[link])[0])
        with patch.object(cl.urllib.request, "urlopen", return_value=BytesIO(b"archive")) as fetch:
            cl.check_external(None, {"entries": [self.entry | {"mirrors": [link]}]})
        self.assertEqual([call.args[0].full_url for call in fetch.call_args_list], [self.entry["primary"]])
        self.assertNotIn("user@", str(cl.fails))

    def test_only_verified_copies_can_add_checksum_filenames(self):
        link = {"url": HOST + "/index.php", "filename": "old.zip"}
        self.assertIn("file: true", self.check(mirrors=[link])[0])
        self.assertEqual(self.check(mirrors=[link | {"file": True}]), [])

    def test_site_checksums_cover_direct_files_once_and_only_those_files(self):
        digest = self.entry["sha256"].lower()
        self.entry["mirrors"].append(dict(url=HOST + "/index.php", file=True, filename="old.zip"))
        files = {"entries": [self.entry, self.entry | dict(primary=HOST + "/download.php?id=2",
                                                            filename="second pack.zip")]}
        maps = [("shared.md", self.entry), ("map.md", dict(primary=HOST + "/map.zip", sha256=digest)),
                ("page.md", dict(primary=HOST + "/home", file=False, sha256=digest))]
        with tempfile.TemporaryDirectory() as public:
            path = Path(public) / "files/sha256sums.txt"
            path.parent.mkdir()

            def check(*names):
                cl.fails.clear()
                path.write_text("".join(f"{digest}  {name}\n" for name in names), encoding="utf-8")
                cl._check_site_sums(public, cl._expected_site_sums(files, maps))
                return cl.fails

            names = ["game.zip", "second pack.zip", "old.zip", "map.zip"]
            self.assertIn("missing checksum for old.zip", check(*names[:2], "map.zip")[0])
            self.assertEqual(check(*names), [])
            self.assertIn("missing checksum for map.zip", check(*names[:-1])[0])
            self.assertIn("unexpected checksum for home", check(*names, "home")[0])
            self.assertIn("duplicate checksum", check(*names, "game.zip")[0])
            maps[1][1]["sha256"] = "f" * 64
            self.assertIn("incorrect SHA-256 for map.zip", check(*names)[0])
            maps[1][1]["filename"] = "old.zip"
            self.assertIn("conflicting SHA-256", check(*names)[0])

    def test_future_check_cannot_hide_a_stale_record(self):
        cl.check_verified({"servers": [{"name": "test", "verified": "9999-01-01"}]}, 90)
        self.assertIn("future", cl.fails[0])

    def test_non_hex_digest(self):
        self.assertIn("sha256", self.check(sha256="z" * 64)[0])

    def test_two_mirrors_do_not_replace_the_primary(self):
        self.assertTrue(self.check(primary="", mirrors=[{"url": HOST + "/a"}, {"url": HOST + "/b"}]))

    def test_duplicate_and_fragment_are_not_fallbacks(self):
        for suffix in ("", "#download"):
            with self.subTest(suffix=suffix):
                self.assertTrue(self.check(mirrors=[{"url": self.entry["primary"] + suffix}]))


class CommunityDirectory(unittest.TestCase):
    def setUp(self):
        cl.fails.clear()
        self.addCleanup(cl.fails.clear)
        self.today = cl.dt.date.today()

    def test_missing_or_private_addresses_cannot_count_as_verified(self):
        for group, url in (("places", ""), ("people", "https://user@host"),
                           ("projects", "github.com/owner/repo")):
            with self.subTest(group=group):
                cl.fails.clear()
                cl.check_verified({group: [dict(name="Example", verified=self.today, url=url)]}, 90)
                self.assertIn(group + "/Example", cl.fails[0])
                self.assertNotIn("user@", cl.fails[0])

    def test_repository_history_is_as_of_the_review(self):
        project = dict(name="Editor", verified=self.today, url="https://github.com/owner/repo")
        cl.check_verified({"projects": [project, project | {"commit": self.today + cl.dt.timedelta(days=1)}]}, 90)
        self.assertIn("commit:", cl.fails[0])
        self.assertIn("newer than", cl.fails[1])
        cl.fails.clear()
        cl.check_verified({"projects": [project | {"commit": "1999-01-01"},
                                        project | {"url": "https://example.com/mod"}]}, 90)
        self.assertEqual(cl.fails, [])


class ServerListings(unittest.TestCase):
    def setUp(self):
        cl.fails.clear()
        self.addCleanup(cl.fails.clear)
        self.servers = [dict(name=name, address=f"play.example.org:{port}", game="HexenWorld",
                             region="Canada", client="Hammer of Thyrion", map="hwdm1",
                             listing=HOST + "/games.txt", verified=cl.dt.date.today().isoformat())
                        for name, port in (("DM", 26955), ("Siege", 26950))]

    def test_join_fields_and_port_are_required_offline(self):
        cl.check_verified({"servers": self.servers}, 90)
        self.assertEqual(cl.fails, [])
        for key, value in (("address", "host:0"), ("address", "host:65536"),
                           ("address", "host"), ("game", "HW"), ("listing", ""),
                           ("listing", "https://"), ("client", " "), ("map", "")):
            with self.subTest(key=key, value=value):
                cl.fails.clear()
                cl.check_verified({"servers": [self.servers[0] | {key: value}]}, 90)
                self.assertIn("servers/DM", cl.fails[0])

    def check(self, result):
        cl.fails.clear()
        with patch.object(cl.urllib.request, "urlopen", side_effect=[result]) as fetch:
            cl.check_external({"servers": self.servers}, None)
        request = fetch.call_args.args[0]
        self.assertEqual((request.get_method(), request.full_url), ("GET", HOST + "/games.txt"))
        return cl.fails

    def test_shared_list_requires_the_whole_endpoint(self):
        dm = b"PLAY.EXAMPLE.ORG:26955\r\n"
        self.assertEqual(self.check(BytesIO(dm + b"\nplay.example.org:26950")), [])
        errors = self.check(BytesIO(dm + b"otherplay.example.org:26950\n"))
        self.assertEqual(len(errors), 1)
        self.assertIn("Siege (play.example.org:26950) not advertised", errors[0])

    def test_listing_cannot_bypass_archive_digest_check(self):
        url = self.servers[0]["listing"]
        entry = dict(primary=url, bytes=23, sha256="a" * 64)
        with patch.object(cl.urllib.request, "urlopen", return_value=BytesIO(b"play.example.org:26955\n")):
            cl.check_external({"servers": self.servers[:1]}, {"entries": [entry]})
        self.assertIn("cannot also be a file download", cl.fails[0])

    def test_unreadable_source_is_not_a_missing_server(self):
        for body in (b"", b"<html>ok</html>", b"\xff:1234", b"a:1\n" * 65537):
            self.assertIn("cannot verify", self.check(BytesIO(body))[0])
        self.assertIn("HTTP 403", self.check(HTTPError(HOST, 403, "", None, None))[0])


class ReleaseSweep(unittest.TestCase):
    def setUp(self):
        self.addCleanup(cl.fails.clear)
        self.entries = []
        page = HOST + "/releases/tag/2.0"
        sums = HOST + "/releases/download/2.0/SHA256SUMS"
        self.release = {"tag_name": "2.0", "html_url": page, "assets": []}
        for key, suffix in (("hexenwail", "-windows-x86_64.zip"),
                            ("hexenwail-linux", "-linux-x86_64.zip"),
                            ("hexenwail-appimage", "-x86_64.AppImage"),
                            ("hexenwail-flatpak", ".flatpak")):
            name = "hexenwail-2.0" + suffix
            url = HOST + "/releases/download/2.0/" + name
            digest = hashlib.sha256(name.encode()).hexdigest()
            self.entries.append(dict(id=key, version="2.0", primary=url, bytes=12, sha256=digest.upper(),
                                     mirrors=[{"url": page}, {"url": sums}]))
            self.release["assets"].append(dict(name=name, browser_download_url=url, size=12,
                                                digest="sha256:" + digest))
        self.release["assets"].append(dict(name="SHA256SUMS", browser_download_url=sums))

    def check(self, result=None):
        cl.fails.clear()
        if result is None:
            result = BytesIO(json.dumps(self.release).encode())
        with patch.object(cl.urllib.request, "urlopen", side_effect=[result]):
            cl._check_hexenwail_release({"entries": self.entries})
        return cl.fails

    def test_published_checksums_are_read_once_and_match_each_package(self):
        with patch.object(cl.urllib.request, "urlopen", return_value=BytesIO(json.dumps(self.release).encode())):
            manifest = cl._check_hexenwail_release({"entries": self.entries})
        url = self.entries[0]["mirrors"][1]["url"]
        rows = [e["sha256"] + "  " + e["primary"].split("/")[-1] for e in self.entries]

        def sweep(lines):
            cl.fails.clear()
            response = BytesIO("\r\n".join(lines).encode())
            with patch.object(cl.urllib.request, "urlopen", side_effect=[response]) as fetch:
                cl.check_external({"projects": [{"url": url}]}, None, release_sums=manifest)
            req = fetch.call_args.args[0]
            self.assertEqual((req.get_method(), req.full_url), ("GET", url))
            return cl.fails

        self.assertEqual(sweep([rows[0].replace("  ", " *"), *rows[1:]]), [])
        self.assertIn("missing checksum for hexenwail-2.0.flatpak", sweep(rows[:-1])[0])
        swapped = rows[1][:64] + rows[0][64:]
        self.assertIn("incorrect SHA-256 for hexenwail-2.0-windows", sweep([swapped, *rows[1:]])[0])
        self.assertIn("duplicate checksum", sweep([*rows, swapped])[0])
        self.assertIn("invalid checksum line", sweep(["<html>not a manifest</html>"])[0])
        self.assertIn("exceeds", sweep(["x" * 65537])[0])

    def test_old_tag_or_wrong_platform_despite_working_files(self):
        self.assertEqual(self.check(), [])
        windows, linux = self.entries[:2]
        linux["version"] = "1.9"
        self.assertIn("hexenwail-linux", self.check()[0])
        linux.update(windows, id="hexenwail-linux")
        self.assertIn("hexenwail-2.0-linux-x86_64.zip", self.check()[0])

    def test_old_manifest_is_not_a_valid_reference_for_new_packages(self):
        self.entries[0]["mirrors"][1]["url"] = HOST + "/releases/download/1.9/SHA256SUMS"
        self.assertIn("SHA256SUMS for 2.0", self.check()[0])
        self.release["assets"].pop()
        self.assertIn("missing SHA256SUMS", self.check()[0])

    def test_missing_package_and_changed_release_bytes(self):
        self.entries.pop()
        self.assertIn("flatpak", self.check()[0])
        self.release["assets"][0]["size"] += 1
        self.release["assets"][1]["digest"] = "sha256:" + "0" * 64
        del self.release["assets"][2]
        failures = self.check()
        self.assertIn("windows-x86_64.zip", failures[0])
        self.assertIn("linux-x86_64.zip", failures[1])
        self.assertIn("missing hexenwail-2.0-x86_64.AppImage", failures[2])

    def test_unverified_release_is_not_a_stale_package(self):
        for result in (HTTPError(HOST, 403, "", {}, None), BytesIO(b"<html>"), BytesIO(b"{}")):
            failures = self.check(result)
            self.assertIn("releases/latest", failures[0])
            self.assertNotIn("files.yaml", failures[0])


class DiscordSweep(unittest.TestCase):
    url = "https://discord.gg/Ab-C9"
    api = "https://discord.com/api/v10/invites/Ab-C9"

    def setUp(self):
        cl.fails.clear()
        cl.warns.clear()
        self.addCleanup(cl.fails.clear)
        self.addCleanup(cl.warns.clear)

    def check(self, result, url=None):
        cl.fails.clear()
        with patch.object(cl.urllib.request, "urlopen", side_effect=[result]) as fetch:
            cl.check_external({"places": [{"url": url or self.url}]}, None)
        return fetch.call_args.args[0]

    def test_invite_uses_api_not_landing_page(self):
        for url in (self.url, "https://discord.com/invite/Ab-C9/?src=web#join"):
            with self.subTest(url=url):
                req = self.check(BytesIO(b'{"code":"Ab-C9","guild":{"name":"FTE"},"expires_at":null}'), url)
                self.assertEqual(cl.fails, [])
                self.assertEqual((req.get_method(), req.full_url), ("GET", self.api))

    def test_unrelated_site_still_uses_head(self):
        url = "https://discord.gg.example.org/Ab-C9"
        req = self.check(BytesIO(), url)
        self.assertEqual(cl.fails, [])
        self.assertEqual((req.get_method(), req.full_url), ("HEAD", url))

    def test_unknown_invite_and_api_failures_are_distinct(self):
        for status, reason in ((404, "unknown or expired"), (429, "rate limited"), (503, "cannot verify")):
            with self.subTest(status=status):
                self.check(HTTPError(self.api, status, "", {}, None))
                self.assertIn(self.url, cl.fails[0])
                self.assertIn(reason, cl.fails[0])
                self.assertIn(f"HTTP {status}", cl.fails[0])
        self.check(URLError("connection refused"))
        self.assertIn("cannot verify", cl.fails[0])

    def test_success_requires_the_requested_server_invite(self):
        for body in (b"<html>join</html>", b"null", b'{"code":"Ab-C9"}',
                     b'{"code":"Ab-C9","guild":{"name":"FTE"}}' + b" " * 262144,
                     b'{"code":"different","guild":{"name":"FTE"}}'):
            with self.subTest(body=body):
                self.check(BytesIO(body))
                self.assertIn(self.url, cl.fails[0])

    def test_expiration_is_checked_even_on_success(self):
        for expires, error in (("2000-01-01T00:00:00+00:00", "expired"), ("invalid", "invalid"),
                               ("9999-01-01T00:00:00+00:00", None)):
            with self.subTest(expires=expires):
                self.check(BytesIO(b'{"code":"Ab-C9","guild":{"name":"FTE"},"expires_at":"%s"}'
                                   % expires.encode()))
                if error:
                    self.assertIn(error, cl.fails[0])
                else:
                    self.assertEqual(cl.fails, [])


class DownloadSweep(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_HEAD(self):
                if self.path == "/gone":
                    self.send_error(403)
                elif self.path == "/missing":
                    self.send_error(501)
                elif self.path in ("/head-error", "/server-error"):
                    self.send_error(500)
                else:
                    self.send_error(405)

            def do_GET(self):
                if self.path == "/server-error":
                    self.send_error(500)
                    return
                if self.path in ("/gone", "/missing", "/removed"):
                    self.send_error(404)
                    return
                if self.path == "/blocked":
                    self.send_error(403)
                    return
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"<html>moved</html>" if self.path == "/page" else b"archive")

        server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.root = f"http://127.0.0.1:{server.server_port}"
        thread = threading.Thread(target=server.serve_forever, args=(0.01,))
        thread.start()
        cls.addClassCleanup(server.server_close)
        cls.addClassCleanup(thread.join)
        cls.addClassCleanup(server.shutdown)

    def setUp(self):
        cl.fails.clear()
        cl.warns.clear()
        self.addCleanup(cl.fails.clear)
        self.addCleanup(cl.warns.clear)
        self.entry = dict(primary=self.root + "/file", mirrors=[{"url": self.root + "/source"}],
                          bytes=7, sha256=hashlib.sha256(b"archive").hexdigest().upper())

    def test_published_directory_links_share_the_download_sweep(self):
        with tempfile.TemporaryDirectory() as d:
            for section, target in (("links", "/gone#files"), ("play/get-the-game", "/file")):
                path = Path(d, section, "index.html")
                path.parent.mkdir(parents=True)
                path.write_text(f'<nav><a href="{self.root}/unused">Nav</a></nav>'
                                f'<main><a href="{self.root}{target}">Get it</a>'
                                '<a href="../">Home</a><!-- <a href="https://invalid"> --></main>'
                                f'<footer><a href="{self.root}/other">Other</a></footer>')
            entry = self.entry | {"mirrors": [], "sha256": "0" * 64}
            checked = cl.check_external(None, {"entries": [entry]}, directory_links=cl._directory_links(d))
            self.assertEqual(checked, 2)
            self.assertIn("expected SHA-256", cl.fails[0])
            self.assertIn("/gone -> HTTP 404", cl.fails[1])

    def test_landing_page_accepts_get_but_not_head(self):
        cl.check_external(None, {"entries": [self.entry]})
        self.assertEqual(cl.fails, [])
        self.assertEqual(cl.warns, [])

    def test_head_server_error_uses_the_status_of_the_page(self):
        cl.check_external(None, None, directory_links=[self.root + "/head-error", self.root + "/server-error"])
        self.assertEqual(cl.fails, [f"dead outbound link: {self.root}/server-error -> HTTP 500"])

    def test_refused_head_does_not_hide_a_missing_page(self):
        for path in ("/gone", "/missing", "/removed"):
            with self.subTest(path=path):
                cl.fails.clear()
                url = self.root + path
                cl.check_external({"people": [{"url": url}]}, None)
                self.assertIn(f"{url} -> HTTP 404", cl.fails[0])

    def test_blocked_reference_needs_manual_review(self):
        cl.check_external({"places": [{"url": self.root + "/blocked"}]}, None)
        self.assertEqual(cl.fails, [])
        self.assertIn("HTTP 403 on GET", cl.warns[0])

    def test_html_success_is_not_the_archive(self):
        cl.check_external(None, {"entries": [self.entry | {"primary": self.root + "/page",
                                                          "bytes": len(b"<html>moved</html>")}]})
        self.assertIn("expected SHA-256", cl.fails[0])

    def test_file_mirror_must_match_the_primary(self):
        for path, error in (("/copy", None), ("/page", "expected 7 bytes"), ("/blocked", "HTTP 403")):
            with self.subTest(path=path):
                cl.fails.clear()
                copy = {"url": self.root + path, "file": True}
                cl.check_external(None, {"entries": [self.entry | {"mirrors": [copy]}]})
                self.assertEqual(cl.warns, [])
                if error:
                    self.assertIn(error, cl.fails[0])
                else:
                    self.assertEqual(cl.fails, [])

    def test_truncated_file_is_rejected_even_if_digest_matches(self):
        cl.check_external(None, {"entries": [self.entry | {"bytes": 8}]})
        self.assertIn("expected 8 bytes, received 7", cl.fails[0])

    def test_refused_download_is_a_failure(self):
        cl.check_external(None, {"entries": [self.entry | {"primary": self.root + "/blocked"}]})
        self.assertIn("HTTP 403", cl.fails[0])

    def test_two_versions_cannot_share_a_url_with_different_hashes(self):
        cl.check_external(None, {"entries": [self.entry | {"sha256": "0" * 64}, self.entry]})
        self.assertIn("conflicting SHA-256", cl.fails[0])


@unittest.skipUnless(importlib.util.find_spec("yaml"), "PyYAML required for map front matter")
class MapSweep(unittest.TestCase):
    def setUp(self):
        cl.fails.clear()
        cl.warns.clear()
        self.addCleanup(cl.fails.clear)
        self.addCleanup(cl.warns.clear)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.maps = Path(temp.name)
        self.url = "https://example.org/release"
        self.digest = hashlib.sha256(b"archive").hexdigest()

    def page(self, name, fields):
        (self.maps / f"{name}.md").write_text(
            f"---\ntitle: Release\n{fields}\n---\n# Heading\n[Not YAML](url)\n", encoding="utf-8")

    def sweep(self, body=b"archive", files=None, community=None):
        with patch.object(cl.urllib.request, "urlopen", side_effect=lambda *a, **kw: BytesIO(body)) as fetch:
            cl.check_external(community, files, cl._map_downloads(cl._map_records(self.maps)))
        return [(c.args[0].get_method(), c.args[0].full_url) for c in fetch.call_args_list]

    def test_shared_archive_keeps_file_checks_across_catalogues(self):
        self.page("one", f"download:\n  primary: {self.url}\n  sha256: {self.digest}\n  size: 7 bytes")
        self.page("two", f"download:\n  primary: {self.url}#two\n  sha256: {self.digest.upper()}\n  size: 7 bytes")
        files = {"entries": [dict(primary=self.url, sha256=self.digest, bytes=7)]}
        community = {"projects": [{"url": self.url + "#project"}]}
        self.assertEqual(self.sweep(b"archive-extra", files, community), [("GET", self.url)])
        self.assertIn("expected 7 bytes, received at least 8", cl.fails[0])

    def test_map_copy_is_checked_even_when_primary_is_a_landing_page(self):
        self.page("map", f"""download:
  primary: {self.url}
  file: false
  sha256: {self.digest}
  size: 7 bytes
  mirrors:
    - {{url: {self.url}/copy, file: true}}
    - {{url: {self.url}/guide}}""")
        for body, error in ((b"changed", "expected SHA-256"), (b"short", "expected 7 bytes")):
            with self.subTest(body=body):
                cl.fails.clear()
                self.assertEqual(len(self.sweep(body)), 3)
                self.assertEqual(len(cl.fails), 1)
                self.assertIn(f"{self.url}/copy: {error}", cl.fails[0])

    def test_map_mirror_needs_checksum_marker_even_offline(self):
        self.page("pack", f"""download:
  primary: {self.url}
  sha256: {self.digest}
  mirrors:
    - {{label: "Mirror: archive", url: {self.url}/copy}}""")
        list(cl._map_records(self.maps))
        self.assertIn("pack.md", cl.fails[0])
        self.assertIn("file: true", cl.fails[0])

    def test_map_mirrors_must_offer_distinct_downloads(self):
        for duplicate in (self.url, self.url + "#copy", self.url + "?v=2#other"):
            with self.subTest(duplicate=duplicate):
                cl.fails.clear()
                self.page("mod", f"""download:
  primary: {self.url}
  sha256: {self.digest}
  size: 7 bytes
  mirrors:
    - {{url: "{self.url}?v=2", file: true}}
    - {{url: "{duplicate}", file: true}}""")
                list(cl._map_records(self.maps))
                self.assertEqual(len(cl.fails), 1)
                self.assertIn("mirrors[1] must be distinct", cl.fails[0])

    def test_invalid_mirror_cannot_silently_skip_verification(self):
        for link, error in (("{url: https://user@example.org/copy}", "without credentials"),
                            ("{url: https://example.org/copy, file: 'true'}", "boolean"),
                            ("{url: https://example.org/copy, file: true}", "download.sha256")):
            with self.subTest(link=link):
                cl.fails.clear()
                self.page("map", f"download:\n  primary: {self.url}\n  file: false\n  mirrors: [{link}]")
                self.assertEqual(self.sweep(), [("GET", self.url)])
                self.assertIn(error, cl.fails[0])
                self.assertNotIn("user@", cl.fails[0])

    def test_inexact_map_sizes_cannot_disable_byte_limit(self):
        for size in ("", "1 MB", "0 bytes", "1,00 bytes", "-4 bytes"):
            with self.subTest(size=size):
                cl.fails.clear()
                self.page("map", f"download:\n  primary: {self.url}\n  size: {size}\n  sha256: {self.digest}")
                self.assertEqual(self.sweep(), [])
                self.assertIn("download.size", cl.fails[0])

    def test_offline_map_mirror_cannot_disagree_with_catalogue(self):
        files = {"entries": [dict(primary=self.url, sha256=self.digest, bytes=7)]}
        self.page("pack", f"""download:
  primary: {self.url}/info
  file: false
  size: 8 bytes
  sha256: {self.digest}
  mirrors:
    - {{url: {self.url}#mirror, file: true}}""")
        cl._collect_links(None, files, cl._map_downloads(cl._map_records(self.maps)))
        self.assertIn("conflicting SHA-256 or byte counts", cl.fails[0])

    def test_exact_sizes_must_agree_for_shared_archives(self):
        for name, size in (("a", "1,000"), ("b", "2,000")):
            self.page(name, f"download:\n  primary: {self.url}\n  sha256: {self.digest}\n  size: {size} bytes")
        self.assertEqual(self.sweep(), [("GET", self.url)])
        self.assertIn("conflicting SHA-256 or byte counts", cl.fails[0])
        self.assertIn("expected 1000 bytes, received 7", cl.fails[1])

    def test_landing_page_excludes_fragment_and_unpublished_downloads(self):
        self.page("page", f"download:\n  primary: {self.url}#key\n  file: false\n  sha256: {self.digest}")
        self.page("lost", "sources: [{url: https://example.org/source}]")
        self.page("_index", "download: {primary: https://example.org/index}")
        self.page("draft", "draft: true\ndownload: {primary: https://example.org/draft}")
        self.assertEqual(self.sweep(b"<html>download here</html>"), [("GET", self.url)])
        self.assertEqual(cl.fails, [])

    def test_missing_digest_is_not_a_landing_page(self):
        self.page("map", f"download:\n  primary: {self.url}")
        self.assertEqual(self.sweep(), [])
        self.assertIn("download.sha256", cl.fails[0])

    def test_rejects_credentials_without_echoing_the_url(self):
        self.page("map", "download:\n  primary: https://user@example.org/map\n  file: false")
        self.assertEqual(self.sweep(), [])
        self.assertIn("without credentials", cl.fails[0])
        self.assertNotIn("user@", cl.fails[0])


if __name__ == "__main__":
    unittest.main()
