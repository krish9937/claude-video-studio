#!/usr/bin/env python3
"""freshness.py - tell any agent which knowledge in this repo is stale and must be re-researched.

Every reference file can carry ONE freshness tag (first 15 lines), e.g.
    <!-- freshness: verified=2026-12-20 ttl=30 topic=platforms -->
verified = date the facts were last checked against live sources
ttl      = days the facts stay trustworthy (fast-moving: 14-30, craft: 90-180, evergreen: 365)
topic    = short key used by the update protocol (AGENTS.md section 4) to pick the research brief
superseded_by=<file> (optional) = a newer file wins on conflict and carries the clock; this one is skipped

Files without a tag fall back to the first ISO date found in the first 15 lines (e.g. "researched 2026-10-01")
with a default ttl of 90 days, and are reported as UNTAGGED so an agent can tag them.

Usage:
    python freshness.py                 # report for the whole repo (exit 0)
    python freshness.py --due           # only stale/untagged rows; exit 1 if anything is due (for CI/cron)
    python freshness.py --json          # machine-readable
    python freshness.py --links FILE    # HEAD-check every URL in FILE (slow, network) and list dead ones
    python freshness.py --today 2026-12-30   # pretend today is that date
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
# Knowledge folders only. SKILL.md files can't carry the tag (frontmatter must be line 1); root docs aren't knowledge.
SCAN_DIRS = ["content-studio/references"]
SKIP_PARTS = {".git", "node_modules", "templates", "hyperframes", "social-media-skills", "tools-sources", "__pycache__"}
TAG_RE = re.compile(r"freshness:\s*verified=(\d{4}-\d{2}-\d{2})\s+ttl=(\d+)(?:\s+topic=([\w\-]+))?(?:\s+superseded_by=([\w\-./]+))?")
DATE_RE = re.compile(r"(20\d{2}-\d{2}-\d{2})")
DEFAULT_TTL = 90


def scan(today: dt.date):
    seen, rows = set(), []
    for d in SCAN_DIRS:
        base = REPO / d
        if not base.exists():
            continue
        files = base.rglob("*.md")
        for f in files:
            if f in seen or SKIP_PARTS & set(f.relative_to(REPO).parts):
                continue
            seen.add(f)
            try:
                head = "".join(f.open(encoding="utf-8", errors="replace").readlines()[:15])
            except OSError:
                continue
            m = TAG_RE.search(head)
            if m and m[4]:
                continue  # superseded_by=<newer file>: the newer file carries the freshness clock
            if m:
                verified, ttl, topic, tagged = dt.date.fromisoformat(m[1]), int(m[2]), m[3] or "-", True
            else:
                dm = DATE_RE.search(head)
                if not dm:
                    continue  # undated file = evergreen process doc; not tracked
                try:
                    verified = dt.date.fromisoformat(dm[1])
                except ValueError:
                    continue
                ttl, topic, tagged = DEFAULT_TTL, "-", False
            due = verified + dt.timedelta(days=ttl)
            rows.append({
                "file": str(f.relative_to(REPO)).replace("\\", "/"),
                "verified": verified.isoformat(), "ttl": ttl, "topic": topic,
                "due": due.isoformat(), "days_left": (due - today).days, "tagged": tagged,
            })
    # the trend log has its own NEXT DUE line
    log = REPO / "content-studio/references/trend-research-log.md"
    if log.exists():
        m = re.search(r"NEXT DUE:\s*(\d{4}-\d{2}-\d{2})", log.read_text(encoding="utf-8", errors="replace"))
        if m:
            due = dt.date.fromisoformat(m[1])
            rows.append({"file": "TREND PASS (trend-research-log.md)", "verified": "-", "ttl": 14, "topic": "trends",
                         "due": due.isoformat(), "days_left": (due - today).days, "tagged": True})
    rows.sort(key=lambda r: r["days_left"])
    return rows


def check_links(path: Path):
    urls = sorted(set(re.findall(r"https?://[^\s)\]>\"'`]+", path.read_text(encoding="utf-8", errors="replace"))))
    dead = []
    for u in urls:
        u = u.rstrip(".,;")
        try:
            req = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "skill-freshness-check"})
            with urllib.request.urlopen(req, timeout=10) as r:
                if r.status >= 400:
                    dead.append((u, r.status))
        except Exception as e:  # noqa: BLE001 - report every failure kind
            code = getattr(e, "code", type(e).__name__)
            if code not in (403, 405, 429):  # many sites refuse HEAD/bots; not proof the page is gone
                dead.append((u, code))
    return urls, dead


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--due", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--links")
    ap.add_argument("--today")
    a = ap.parse_args()

    if a.links:
        urls, dead = check_links(Path(a.links))
        print(f"{len(urls)} urls, {len(dead)} dead/unreachable")
        for u, c in dead:
            print(f"  {c}  {u}")
        return 1 if dead else 0

    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    rows = scan(today)
    if a.due:
        rows = [r for r in rows if r["days_left"] <= 0 or not r["tagged"]]
    if a.json:
        print(json.dumps(rows, indent=1))
    else:
        print(f"freshness report {today}  (repo {REPO.name})")
        for r in rows:
            state = "STALE" if r["days_left"] <= 0 else ("soon " if r["days_left"] <= 7 else "ok   ")
            tag = "" if r["tagged"] else "  [UNTAGGED: add a freshness tag]"
            print(f"{state} {r['days_left']:>5}d  {r['topic']:<14} {r['file']}{tag}")
        stale = sum(r["days_left"] <= 0 for r in rows)
        print(f"\n{stale} stale. Refresh them with the update protocol in AGENTS.md section 4 (repo root).")
    return 1 if a.due and rows else 0


if __name__ == "__main__":
    sys.exit(main())
