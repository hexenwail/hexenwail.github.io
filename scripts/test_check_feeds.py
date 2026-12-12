#!/usr/bin/env python3
"""Tests for check-feeds.py: one valid site, then one broken file per rule.

Run: python3 scripts/test_check_feeds.py
"""
import importlib.util
import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check_feeds", os.path.join(HERE, "check-feeds.py"))
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)

RSS_OK = """<?xml version="1.0"?>
<rss version="2.0"><channel><title>T</title><link>https://x/</link><description>D</description>
<item><title>A</title><link>https://x/a/</link><pubDate>Wed, 06 Jun 2018 12:00:00 +0000</pubDate><guid>https://x/a/</guid></item>
</channel></rss>"""

ATOM_OK = """<?xml version="1.0"?>
<feed xmlns="http://www.w3.org/2005/Atom"><id>https://x/</id><title>T</title><updated>2018-06-06T12:00:00Z</updated>
<entry><id>https://x/a/</id><title>A</title><updated>2018-06-06T12:00:00+00:00</updated><link href="https://x/a/"/></entry>
</feed>"""

SITEMAP_OK = """<?xml version="1.0"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://x/</loc></url></urlset>"""


def run(files: dict[str, str]) -> tuple[int, str]:
    cf.fails.clear()
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            p = os.path.join(d, name)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as f:
                f.write(body)
        out = io.StringIO()
        with redirect_stdout(out):
            rc = cf.main(["--public", d])
    return rc, out.getvalue()


class CheckFeeds(unittest.TestCase):
    def test_valid_site_passes(self):
        rc, out = run({"index.xml": RSS_OK, "news/atom.xml": ATOM_OK, "sitemap.xml": SITEMAP_OK})
        self.assertEqual(rc, 0, out)
        self.assertIn("1 atom, 1 rss, 1 sitemap", out)

    def assertFails(self, files, needle):
        rc, out = run(files)
        self.assertEqual(rc, 1, out)
        self.assertIn(needle, out)

    def test_not_well_formed(self):
        self.assertFails({"index.xml": RSS_OK.replace("</channel>", "")}, "not well-formed")

    def test_rss_missing_channel_title(self):
        self.assertFails({"index.xml": RSS_OK.replace("<title>T</title>", "")}, "channel has no <title>")

    def test_rss_bad_pubdate(self):
        self.assertFails({"index.xml": RSS_OK.replace("Wed, 06 Jun 2018 12:00:00 +0000", "2018-06-06")},
                         "is not RFC 822")

    def test_rss_item_without_link(self):
        self.assertFails({"index.xml": RSS_OK.replace("<link>https://x/a/</link>", "")}, "no <link>")

    def test_rss_duplicate_guid(self):
        item = RSS_OK[RSS_OK.index("<item>"):RSS_OK.index("</item>") + 7]
        self.assertFails({"index.xml": RSS_OK.replace(item, item + item)}, "duplicate guid")

    def test_atom_entry_missing_id(self):
        self.assertFails({"atom.xml": ATOM_OK.replace("<id>https://x/a/</id>", "")}, "no <id>")

    def test_atom_bad_date(self):
        self.assertFails({"atom.xml": ATOM_OK.replace("2018-06-06T12:00:00+00:00", "June 6")},
                         "is not RFC 3339")

    def test_sitemap_duplicate_loc(self):
        self.assertFails({"sitemap.xml": SITEMAP_OK.replace("</urlset>", "<url><loc>https://x/</loc></url></urlset>")},
                         "duplicate loc")

    def test_unknown_root(self):
        self.assertFails({"other.xml": "<?xml version='1.0'?><html/>"}, "unrecognised root")

    def test_missing_public(self):
        self.assertEqual(cf.main(["--public", "/nonexistent-dir-for-test"]), 2)


if __name__ == "__main__":
    unittest.main()
