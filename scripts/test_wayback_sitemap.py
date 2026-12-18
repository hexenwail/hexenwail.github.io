#!/usr/bin/env python3
"""Tests for wayback-sitemap.py, offline: a fake Wayback Machine and a fake clock.

Run: python3 scripts/test_wayback_sitemap.py
"""
import importlib.util
import io
import json
import os
import sys
import unittest
import urllib.parse
from contextlib import redirect_stderr
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("wayback_sitemap", os.path.join(HERE, "wayback-sitemap.py"))
ws = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ws  # dataclasses look the module up by name
spec.loader.exec_module(ws)

NOW = datetime(2026, 12, 18, 12, 0, 0, tzinfo=timezone.utc)
SITE = "https://hexenwail.github.io/"


def sitemap(*locs):
    body = "".join(f"<url><loc>{l}</loc></url>" for l in locs)
    return (f'<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"{body}</urlset>").encode()


def ts(dt):
    return dt.strftime("%Y%m%d%H%M%S")


class FakeWayback:
    """captures: url -> datetime or None (never). save_status: url -> override."""

    def __init__(self, captures, save=None, cdx_status=None):
        self.captures = dict(captures)
        self.save_override = save or {}
        self.cdx_status = cdx_status or {}
        self.saves = []
        self.clock = 0.0
        self.save_starts = []

    def fetch(self, url, timeout):
        if url.startswith(ws.CDX):
            q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
            page = q["url"][0]
            assert q["limit"] == ["-1"] and q["filter"] == ["statuscode:200"]
            if page in self.cdx_status:
                return ws.Response(self.cdx_status[page])
            when = self.captures.get(page)
            rows = [["timestamp"]] + ([[ts(when)]] if when else [])
            return ws.Response(200, body=json.dumps(rows).encode())
        assert url.startswith(ws.SAVE), url
        page = url[len(ws.SAVE):]
        self.saves.append(page)
        self.save_starts.append(self.clock)
        self.clock += 7  # a capture takes a while
        if page in self.save_override:
            return self.save_override[page]
        return ws.Response(302, location=f"https://web.archive.org/web/{ts(NOW)}/{page}")

    def sleep(self, s):
        assert s >= 0
        self.clock += s

    def run(self, urls, **kw):
        args = dict(max_age=timedelta(days=90), limit=100, interval=25, lookup_interval=0,
                    budget=3600, dry_run=False)
        args.update(kw)
        return ws.run(urls, self.fetch, now=lambda: NOW, sleep=self.sleep, clock=lambda: self.clock,
                      log=lambda *_: None, **args)


class ParseTests(unittest.TestCase):
    def test_urlset_sorted_and_unique(self):
        self.assertEqual(ws.parse_sitemap(sitemap(SITE + "b/", SITE + "a/", SITE + "b/")),
                         [SITE + "a/", SITE + "b/"])

    def test_index_follows_children(self):
        index = (b'<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                 b"<sitemap><loc>https://x/one.xml</loc></sitemap></sitemapindex>")
        fetch = lambda url, t: ws.Response(200, body=sitemap("https://x/a/"))
        self.assertEqual(ws.parse_sitemap(index, fetch), ["https://x/a/"])

    def test_rejects_other_xml(self):
        with self.assertRaises(ValueError):
            ws.parse_sitemap(b"<rss/>")


class SaveTests(unittest.TestCase):
    def save(self, resp, url=SITE + "a/"):
        return ws.save(url, lambda u, t: resp, NOW)

    def test_fresh_capture_is_ok(self):
        r = ws.Response(302, location=f"https://web.archive.org/web/{ts(NOW)}/{SITE}a/")
        self.assertEqual(self.save(r), ("ok", ts(NOW)))

    def test_port_80_form_is_the_same_page(self):
        r = ws.Response(302, location=f"https://web.archive.org/web/{ts(NOW)}/http://hexenwail.github.io:80/a/")
        self.assertEqual(self.save(r)[0], "ok")

    def test_old_capture_is_not_success(self):
        old = ts(NOW - timedelta(days=30))
        r = ws.Response(302, location=f"https://web.archive.org/web/{old}/{SITE}a/")
        self.assertEqual(self.save(r)[0], "error")

    def test_sign_in_page_is_not_success(self):
        r = ws.Response(302, location="https://archive.org/account/login")
        self.assertEqual(self.save(r)[0], "error")

    def test_other_url_is_not_success(self):
        r = ws.Response(302, location=f"https://web.archive.org/web/{ts(NOW)}/{SITE}b/")
        self.assertEqual(self.save(r)[0], "error")

    def test_429(self):
        self.assertEqual(self.save(ws.Response(429))[0], "rate-limited")


class RunTests(unittest.TestCase):
    def test_skips_fresh_and_orders_never_then_oldest(self):
        fw = FakeWayback({SITE + "fresh/": NOW - timedelta(days=3),
                          SITE + "old/": NOW - timedelta(days=200),
                          SITE + "older/": NOW - timedelta(days=400),
                          SITE + "never/": None})
        rep = fw.run(sorted(fw.captures))
        self.assertEqual(fw.saves, [SITE + "never/", SITE + "older/", SITE + "old/"])
        self.assertEqual((rep.fresh, rep.stale, len(rep.saved)), (1, 3, 3))
        self.assertEqual(rep.exit_code(), 0)

    def test_cap_leaves_the_rest_for_next_run(self):
        fw = FakeWayback({SITE + f"p{i}/": NOW - timedelta(days=100 + i) for i in range(5)})
        fw.run(sorted(fw.captures), limit=2)
        self.assertEqual(fw.saves, [SITE + "p4/", SITE + "p3/"])
        # Next run: those two are fresh now, so it resumes with the next oldest.
        for u in fw.saves:
            fw.captures[u] = NOW
        fw.saves.clear()
        fw.run(sorted(fw.captures), limit=2)
        self.assertEqual(fw.saves, [SITE + "p2/", SITE + "p1/"])

    def test_pacing_between_submission_starts(self):
        fw = FakeWayback({SITE + f"p{i}/": None for i in range(4)})
        fw.run(sorted(fw.captures), interval=25)
        gaps = [b - a for a, b in zip(fw.save_starts, fw.save_starts[1:])]
        self.assertEqual(len(gaps), 3)
        for g in gaps:
            self.assertGreaterEqual(g, 25)
        # Never more than 3 starts in any 60 s window.
        for i, t in enumerate(fw.save_starts):
            self.assertLessEqual(sum(1 for s in fw.save_starts if t <= s < t + 60), 3, i)

    def test_rate_limit_stops_the_run(self):
        urls = [SITE + f"p{i}/" for i in range(4)]
        fw = FakeWayback({u: None for u in urls}, save={urls[1]: ws.Response(429)})
        rep = fw.run(urls)
        self.assertEqual(fw.saves, urls[:2])
        self.assertTrue(rep.stopped.startswith("rate limited"))
        self.assertEqual(rep.exit_code(), 0)  # partial progress, resume next run

    def test_rate_limit_on_first_submission_fails(self):
        fw = FakeWayback({SITE + "a/": None}, save={SITE + "a/": ws.Response(429)})
        self.assertEqual(fw.run([SITE + "a/"]).exit_code(), 1)

    def test_time_budget(self):
        fw = FakeWayback({SITE + f"p{i}/": None for i in range(10)})
        rep = fw.run(sorted(fw.captures), interval=25, budget=60)
        self.assertEqual(len(fw.saves), 3)  # starts at 0, 25, 50; 75 is past the budget
        self.assertEqual(rep.stopped, "time budget reached")

    def test_failure_threshold(self):
        urls = [SITE + f"p{i:02}/" for i in range(20)]
        bad = ws.Response(200)  # no Location: SPN served a page, not a capture
        fw = FakeWayback({u: None for u in urls}, save={urls[0]: bad, urls[1]: bad})
        self.assertEqual(fw.run(urls).exit_code(), 0)  # 2 of 20 = 10%, tolerated
        fw = FakeWayback({u: None for u in urls}, save={u: bad for u in urls[:3]})
        self.assertEqual(fw.run(urls).exit_code(), 1)  # 3 of 20

    def test_lookup_errors_skip_the_page(self):
        fw = FakeWayback({SITE + "a/": None, SITE + "b/": None}, cdx_status={SITE + "a/": 503})
        rep = fw.run([SITE + "a/", SITE + "b/"])
        self.assertEqual(fw.saves, [SITE + "b/"])
        self.assertEqual(rep.exit_code(), 0)
        fw = FakeWayback({SITE + "a/": None, SITE + "b/": None},
                         cdx_status={SITE + "a/": 503, SITE + "b/": 503})
        self.assertEqual(fw.run([SITE + "a/", SITE + "b/"]).exit_code(), 1)

    def test_connection_refused_on_save_stops_the_run(self):
        urls = [SITE + f"p{i}/" for i in range(3)]
        fw = FakeWayback({u: None for u in urls}, save={urls[1]: ws.Response(0, body=b"refused")})
        rep = fw.run(urls)
        self.assertEqual(fw.saves, urls[:2])
        self.assertIn("connection failed", rep.stopped)

    def test_failing_lookups_end_after_a_streak(self):
        urls = [SITE + f"p{i:02}/" for i in range(12)]
        fw = FakeWayback({u: None for u in urls}, cdx_status={u: 0 for u in urls[2:]})
        rep = fw.run(urls)
        # Two pages known; five failures in a row (one long pause before the
        # fifth) end the lookups instead of hammering a refusing server.
        self.assertEqual(fw.saves, urls[:2])
        self.assertEqual(len(rep.lookup_errors), 10)
        self.assertTrue(rep.lookups_stopped)
        self.assertEqual(rep.exit_code(), 1)  # more than half unknown

    def test_lookup_budget_ends_slow_lookups(self):
        # Run 50275532015: failed lookups interleaved with successes never
        # made a streak, and the job timeout killed the run unsummarized.
        urls = [SITE + f"p{i:02}/" for i in range(10)]
        fw = FakeWayback({u: None for u in urls}, cdx_status={u: 0 for u in urls[1::2]})
        rep = fw.run(urls, lookup_interval=10, lookup_budget=35)
        # Lookups start at 0, 10, 20, 30; at 40 the budget is spent.
        self.assertEqual(len(rep.lookup_errors), 2 + 6)
        self.assertIn("lookup time budget", rep.lookups_stopped)
        self.assertEqual(fw.saves, [urls[0], urls[2]])  # still submits what is known
        self.assertIn("Lookups stopped", rep.markdown())

    def test_lookup_warning_names_the_reason(self):
        logged = []
        fw = FakeWayback({SITE + "a/": None, SITE + "b/": None},
                         cdx_status={SITE + "a/": 503, SITE + "b/": 0})
        ws.run([SITE + "a/", SITE + "b/"], fw.fetch, now=lambda: NOW, sleep=fw.sleep,
               clock=lambda: fw.clock, max_age=timedelta(days=90), limit=100, interval=25,
               lookup_interval=0, budget=3600, dry_run=True, log=logged.append)
        self.assertIn("(HTTP 503)", logged[0])
        self.assertIn("connection failed", logged[1])

    def test_lookup_timeout_is_short(self):
        seen = []
        ws.last_capture(SITE, lambda url, t: seen.append(t) or ws.Response(200, body=b""))
        self.assertEqual(seen, [30])

    def test_dry_run_submits_nothing(self):
        fw = FakeWayback({SITE + "a/": None})
        rep = fw.run([SITE + "a/"], dry_run=True)
        self.assertEqual((fw.saves, rep.stale), ([], 1))


class FetchTests(unittest.TestCase):
    def test_refused_connection_is_a_status_not_a_crash(self):
        # A live run crashed here when the Wayback Machine refused connections.
        import socket
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]  # bound but not listening: refused
            r = ws.http_fetch(f"http://127.0.0.1:{port}/", 5)
        self.assertEqual(r.status, 0)


class CliTests(unittest.TestCase):
    def test_refuses_unsafe_pacing_and_volume(self):
        for argv in (["--interval", "10"], ["--limit", "500"], ["--limit", "0"], ["--lookup-interval", "1"]):
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                ws.main(argv)


if __name__ == "__main__":
    unittest.main()
