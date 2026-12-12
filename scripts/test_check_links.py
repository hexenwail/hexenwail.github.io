#!/usr/bin/env python3
"""Tests for check-links.py's /blog/ stub and reserved-path checks: one valid
site, then one breakage per rule.

Run: python3 scripts/test_check_links.py
"""
import importlib.util
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check_links", os.path.join(HERE, "check-links.py"))
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

HOST = "https://hexenwail.github.io"
PAGE = "<!DOCTYPE html><html><head><title>P</title></head><body>page</body></html>"


def redirect(target: str, script: bool = True) -> str:
    js = f'<script>location.replace("{target}" + location.hash);</script>' if script else ""
    return (
        f'<!DOCTYPE html><html><head><link rel="canonical" href="{target}">'
        f'<meta name="robots" content="noindex">'
        f'<meta http-equiv="refresh" content="0; url={target}">{js}</head></html>'
    )


def good_site() -> dict[str, str]:
    """A home page, a section page, a legacy alias page and their stubs."""
    return {
        "index.html": PAGE,
        "news/index.html": PAGE,
        "moved/walk/index.html": PAGE,
        "walk/index.html": redirect(f"{HOST}/moved/walk/", script=False),
        "404.html": PAGE,
        "blog/index.html": redirect(f"{HOST}/"),
        "blog/news/index.html": redirect(f"{HOST}/news/"),
        "blog/moved/walk/index.html": redirect(f"{HOST}/moved/walk/"),
        "blog/walk/index.html": redirect(f"{HOST}/moved/walk/"),
    }


def run(files: dict[str, str], base_path: str = "") -> list[str]:
    cl.fails.clear()
    cl.warns.clear()
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            p = os.path.join(d, name)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                f.write(body)
        routes = cl.build_route_set(d)
        cl.check_blog_stubs(d, routes, base_path)
        cl.check_reserved(routes)
    return list(cl.fails)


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

    def test_subdirectory_build(self):
        site = {
            "index.html": PAGE,
            "news/index.html": PAGE,
            "blog/index.html": redirect("https://example.org/sub/"),
            "blog/news/index.html": redirect("https://example.org/sub/news/"),
        }
        self.assertEqual(run(site, base_path="/sub"), [])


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


if __name__ == "__main__":
    unittest.main()
