#!/usr/bin/env python3
"""Submit the published sitemap to the Wayback Machine, oldest capture first.

The scheduled Wayback workflow used to save only the homepage. This script
covers every <loc> in the published sitemap.xml, while staying inside the
limits Save Page Now (SPN2) documents for clients that are not logged in:

  * 3 captures a minute    -> one submission starts every --interval seconds
                              (default 25, so at most 2.4 a minute)
  * 200 captures a day     -> at most --limit submissions per run (default 100)
  * a capture may take 2 min -> --budget-minutes stops new submissions in time

Lookups are paced too (--lookup-interval, default 4 s). At one a second the
Wayback Machine started refusing connections after a few hundred lookups.

There is no cursor file, cache or commit. The Wayback Machine itself keeps the
state: before submitting, the script asks the CDX API for each page's latest
successful capture and submits only pages whose capture is older than
--max-age-days. It submits pages with no capture first, then the oldest ones.
Anything a run did not reach, because of the cap, the time budget or a rate
limit, is still the oldest next time, so the next run resumes it.

No credentials are used or needed. A 429 from Save Page Now ends the run
early; the remaining pages wait for the next run.

Exit status: 0 on success; 1 when more than a tenth of the submissions fail,
when more than half of the capture lookups fail, or when the first submission
is rate limited; 2 for a bad sitemap.

Standard library only. Run the tests with: python3 scripts/test_wayback_sitemap.py
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Callable, Optional

SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
SAVE = "https://web.archive.org/save/"
CDX = "https://web.archive.org/cdx/search/cdx"
USER_AGENT = "hexenwail-site-wayback (+https://github.com/hexenwail/hexenwail.github.io)"
NEVER = datetime(1970, 1, 1, tzinfo=timezone.utc)
LOOKUP_STREAK = 5    # this many failed lookups in a row ends the lookups
LOOKUP_PAUSE = 120   # seconds to wait before the last try of a failing streak
LOOKUP_TIMEOUT = 30  # seconds for one CDX lookup


@dataclass
class Response:
    status: int
    location: str = ""
    body: bytes = b""


# fetch(url, timeout) -> Response. Redirects are NOT followed, because the
# Location header of the save request is the evidence that a capture was made.
Fetch = Callable[[str, float], Response]


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def http_fetch(url: str, timeout: float) -> Response:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with _opener.open(req, timeout=timeout) as r:
            return Response(r.status, r.headers.get("Location", ""), r.read())
    except urllib.error.HTTPError as e:
        return Response(e.code, e.headers.get("Location", "") if e.headers else "", b"")
    except (urllib.error.URLError, OSError) as e:
        # The Wayback Machine refuses connections from a client it is
        # throttling, so a network failure is a status, not a crash.
        return Response(0, body=str(e).encode())


def parse_sitemap(data: bytes, fetch: Optional[Fetch] = None) -> list[str]:
    """Every <loc>, sorted and de-duplicated. Follows one level of sitemap index."""
    root = ET.fromstring(data)
    if root.tag == SITEMAP_NS + "urlset":
        locs = [e.text.strip() for e in root.iter(SITEMAP_NS + "loc") if e.text and e.text.strip()]
    elif root.tag == SITEMAP_NS + "sitemapindex":
        if fetch is None:
            raise ValueError("sitemap index needs a fetcher")
        locs = []
        for e in root.iter(SITEMAP_NS + "loc"):
            r = fetch(e.text.strip(), 60)
            if r.status != 200:
                raise ValueError(f"child sitemap {e.text.strip()}: HTTP {r.status}")
            locs.extend(parse_sitemap(r.body))
    else:
        raise ValueError(f"not a sitemap: root element {root.tag}")
    return sorted(set(locs))


def last_capture(url: str, fetch: Fetch, why: Optional[list[str]] = None) -> Optional[datetime]:
    """Latest HTTP 200 capture of exactly this URL. NEVER if there is none; None on error.

    On error the reason is appended to why, so the warning says whether the
    lookup was refused, throttled or timed out."""
    q = urllib.parse.urlencode({"url": url, "output": "json", "fl": "timestamp",
                                "filter": "statuscode:200", "limit": "-1"})
    # 30 s, not 60: a lookup that slow has failed, and on a flaky CDX every
    # failure costing a minute stretched a dry run past the job timeout.
    r = fetch(f"{CDX}?{q}", LOOKUP_TIMEOUT)
    if r.status != 200:
        if why is not None:
            why.append(f"HTTP {r.status}" if r.status else
                       "connection failed: " + r.body.decode("utf-8", "replace")[:120])
        return None
    text = r.body.decode("utf-8", "replace").strip()
    if not text:
        return NEVER
    try:
        rows = json.loads(text)
    except ValueError:
        if why is not None:
            why.append("not JSON")
        return None
    if len(rows) < 2:  # header row only
        return NEVER
    try:
        return parse_timestamp(rows[-1][0])
    except (ValueError, IndexError, TypeError):
        if why is not None:
            why.append("unexpected CDX row")
        return None


def parse_timestamp(ts: str) -> datetime:
    return datetime.strptime(ts, "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc)


def select(captures: dict[str, datetime], now: datetime, max_age: timedelta, limit: int) -> list[str]:
    """Pages captured before now - max_age, never-captured and oldest first, at most limit."""
    stale = [(ts, url) for url, ts in captures.items() if now - ts >= max_age]
    stale.sort()
    return [url for _, url in stale[:limit]]


def save(url: str, fetch: Fetch, now: datetime) -> tuple[str, str]:
    """('ok', timestamp) | ('rate-limited', detail) | ('error', detail)."""
    r = fetch(SAVE + url, 270)
    if r.status == 429:
        return "rate-limited", "HTTP 429"
    if r.status == 0:
        return "rate-limited", "connection failed: " + r.body.decode("utf-8", "replace")
    m = re.fullmatch(r"https?://web\.archive\.org/web/(\d{14})/(.+)", r.location or "")
    if not m:
        # A sign-in page, an error page or an empty answer isn't a capture.
        return "error", f"HTTP {r.status}, no capture URL" + (f" (Location: {r.location})" if r.location else "")
    if _norm(m.group(2)) != _norm(url):
        return "error", f"capture is for another URL: {m.group(2)}"
    age = now - parse_timestamp(m.group(1))
    if age > timedelta(days=1) or age < timedelta(minutes=-5):
        # A redirect to an old capture means nothing new was saved.
        return "error", f"redirected to a capture from {m.group(1)}"
    return "ok", m.group(1)


def _norm(u: str) -> str:
    # SPN reports http://host:80/ or https:// forms of the same page.
    u = re.sub(r"^https?://", "", u)
    return re.sub(r"^([^/]+):(80|443)/", r"\1/", u)


@dataclass
class Report:
    pages: int = 0
    lookup_errors: list[str] = field(default_factory=list)
    fresh: int = 0
    stale: int = 0
    saved: list[tuple[str, str]] = field(default_factory=list)
    failed: list[tuple[str, str]] = field(default_factory=list)
    stopped: str = ""
    lookups_stopped: str = ""

    def exit_code(self) -> int:
        attempts = len(self.saved) + len(self.failed)
        if self.pages and len(self.lookup_errors) * 2 > self.pages:
            return 1
        if self.failed and len(self.failed) * 10 > attempts:
            return 1
        if self.stopped.startswith("rate limited") and not self.saved and not self.failed:
            return 1
        return 0

    def markdown(self) -> str:
        lines = ["## Wayback sitemap capture", "",
                 f"- Pages in sitemap: {self.pages}",
                 f"- Captured within the age limit, skipped: {self.fresh}",
                 f"- Due for capture: {self.stale}",
                 f"- Saved this run: {len(self.saved)}",
                 f"- Failed: {len(self.failed)}",
                 f"- Capture lookups that failed: {len(self.lookup_errors)}"]
        if self.lookups_stopped:
            lines.append(f"- Lookups stopped: {self.lookups_stopped}. Pages not looked up wait for the next run.")
        if self.stopped:
            lines.append(f"- Stopped early: {self.stopped}. The rest go first next run.")
        if self.saved:
            lines += ["", "| Page | Capture |", "|---|---|"]
            lines += [f"| {u} | [{ts}](https://web.archive.org/web/{ts}/{u}) |" for u, ts in self.saved]
        if self.failed:
            lines += ["", "| Failed page | Reason |", "|---|---|"]
            lines += [f"| {u} | {why} |" for u, why in self.failed]
        return "\n".join(lines) + "\n"


def run(urls: list[str], fetch: Fetch, *, now: Callable[[], datetime], sleep: Callable[[float], None],
        clock: Callable[[], float], max_age: timedelta, limit: int, interval: float,
        lookup_interval: float, budget: float, dry_run: bool, log=print,
        lookup_budget: float = float("inf")) -> Report:
    rep = Report(pages=len(urls))
    captures: dict[str, datetime] = {}
    streak = 0
    lookup_start = clock()
    for i, url in enumerate(urls):
        if i:
            sleep(lookup_interval)
        # A CDX that answers slowly but not always wrongly never trips the
        # streak below, and once stretched a dry run past the job timeout,
        # killed before it printed anything.  The budget ends the lookups so
        # the summary, and the submissions, always run.
        if clock() - lookup_start >= lookup_budget:
            rep.lookup_errors.extend(urls[i:])
            rep.lookups_stopped = f"lookup time budget reached at {url}"
            log(f"::warning::Lookup time budget reached; {len(urls) - i} pages wait for the next run")
            break
        why: list[str] = []
        ts = last_capture(url, fetch, why)
        if ts is None and streak == LOOKUP_STREAK - 1:
            sleep(LOOKUP_PAUSE)  # throttled or down: one long pause, then one more try
            ts = last_capture(url, fetch, why)
        if ts is None:
            rep.lookup_errors.append(url)
            log(f"::warning::Could not look up captures of {url} ({'; '.join(why)})")
            streak += 1
            if streak >= LOOKUP_STREAK:
                rep.lookup_errors.extend(urls[i + 1:])
                rep.lookups_stopped = f"{LOOKUP_STREAK} in a row failed, from {urls[i - LOOKUP_STREAK + 1]}"
                log(f"::warning::{LOOKUP_STREAK} lookups in a row failed; submitting what is known")
                break
            continue
        streak = 0
        captures[url] = ts
    todo = select(captures, now(), max_age, len(captures))
    rep.stale = len(todo)
    rep.fresh = len(captures) - len(todo)
    todo = todo[:limit]
    if dry_run:
        for url in todo:
            log(f"would save {url} (last capture {captures[url]:%Y-%m-%d})")
        return rep
    start = clock()
    last = None
    for url in todo:
        if last is not None:
            wait = interval - (clock() - last)
            if wait > 0:
                sleep(wait)
        # After the wait, so the budget bounds when the last submission starts.
        if clock() - start >= budget:
            rep.stopped = "time budget reached"
            break
        last = clock()
        status, detail = save(url, fetch, now())
        if status == "ok":
            rep.saved.append((url, detail))
            log(f"saved {url} at {detail}")
        elif status == "rate-limited":
            rep.stopped = f"rate limited ({detail}) at {url}"
            log(f"::warning::Save Page Now rate limited this run at {url}; stopping")
            break
        else:
            rep.failed.append((url, detail))
            log(f"::warning::{url}: {detail}")
    return rep


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--sitemap", default="https://hexenwail.github.io/sitemap.xml")
    ap.add_argument("--skip", action="append", default=[], help="URL to leave out (repeatable)")
    ap.add_argument("--max-age-days", type=float, default=90)
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--interval", type=float, default=25, help="seconds between submission starts")
    ap.add_argument("--lookup-interval", type=float, default=4,
                    help="seconds between CDX lookups; faster runs got the connection refused")
    ap.add_argument("--budget-minutes", type=float, default=120, help="no new submissions after this")
    ap.add_argument("--lookup-budget-minutes", type=float, default=50,
                    help="no new capture lookups after this; the rest wait for the next run")
    ap.add_argument("--dry-run", action="store_true", help="look up captures, submit nothing")
    a = ap.parse_args(argv)
    if a.lookup_interval < 2:
        ap.error("--lookup-interval below 2 s gets the connection refused by the Wayback Machine")
    if a.interval < 20:
        ap.error("--interval below 20 s would exceed the 3 captures a minute allowed without an account")
    if a.lookup_budget_minutes <= 0:
        ap.error("--lookup-budget-minutes must be positive")
    if not 0 < a.limit <= 200:
        ap.error("--limit must be 1..200, the daily allowance without an account")

    r = http_fetch(a.sitemap, 60)
    if r.status != 200:
        print(f"::error::{a.sitemap}: HTTP {r.status}")
        return 2
    try:
        urls = parse_sitemap(r.body, http_fetch)
    except (ET.ParseError, ValueError) as e:
        print(f"::error::{a.sitemap}: {e}")
        return 2
    skip = set(a.skip)
    urls = [u for u in urls if u not in skip]

    rep = run(urls, http_fetch, now=lambda: datetime.now(timezone.utc), sleep=time.sleep,
              clock=time.monotonic, max_age=timedelta(days=a.max_age_days), limit=a.limit,
              interval=a.interval, lookup_interval=a.lookup_interval,
              budget=a.budget_minutes * 60, dry_run=a.dry_run,
              lookup_budget=a.lookup_budget_minutes * 60,
              # Flushed: a run killed by the job timeout must still show
              # how far it got.
              log=lambda *m: print(*m, flush=True))
    summary = rep.markdown()
    print(summary, flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(summary)
    code = rep.exit_code()
    if code:
        print("::error::Too many Wayback submissions or lookups failed; see the summary.")
    return code


if __name__ == "__main__":
    sys.exit(main())
