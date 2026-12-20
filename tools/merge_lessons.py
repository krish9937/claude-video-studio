#!/usr/bin/env python3
"""merge_lessons.py - move lessons from knowledge/lessons/inbox/ into their target files, deterministically.

Lesson file format (one lesson per file, knowledge/lessons/inbox/YYYY-MM-DD-slug.md):
    ---
    date: 2026-12-20
    skill: content-studio
    target: content-studio/references/production-lessons.md   # optional, this is the default
    rule: One imperative sentence: what to do / never do.
    supersedes: L-20261104-old-slug                             # optional
    scope: personal reels | linkutm | all                       # optional
    ---
    Evidence: what happened, user's words, numbers. (free text)

Each lesson is appended under `### [L-YYYYMMDD-slug] rule` in the target, then the inbox file moves to
knowledge/lessons/merged/. A lesson whose rule text already exists in the target is skipped as a duplicate.
If `supersedes` is set, the superseded heading gets a "SUPERSEDED by ..." marker (the text is kept, never deleted).
Usage: python tools/merge_lessons.py [--dry-run]
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INBOX = REPO / "knowledge/lessons/inbox"
MERGED = REPO / "knowledge/lessons/merged"
DEFAULT_TARGET = "content-studio/references/production-lessons.md"


def parse(p: Path):
    t = p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")  # tolerate BOM + CRLF (Windows PowerShell 5.1)
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", t, re.S)
    if not m:
        raise ValueError("missing --- frontmatter ---")
    meta = {}
    for line in m[1].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.split("#")[0].strip()
    if not meta.get("rule") or not meta.get("date"):
        raise ValueError("needs date + rule")
    return meta, m[2].strip()


def main():
    dry = "--dry-run" in sys.argv
    files = sorted(f for f in INBOX.glob("*.md") if f.name.lower() != "readme.md") if INBOX.exists() else []
    if not files:
        print("inbox empty")
        return 0
    MERGED.mkdir(parents=True, exist_ok=True)
    for f in files:
        try:
            meta, body = parse(f)
        except ValueError as e:
            print(f"SKIP {f.name}: {e}")
            continue
        target = REPO / meta.get("target", DEFAULT_TARGET)
        if not target.exists():
            print(f"SKIP {f.name}: target {target} missing")
            continue
        text = target.read_text(encoding="utf-8")
        if meta["rule"] in text:
            print(f"DUP  {f.name}: rule already in {target.name}")
            if not dry:
                shutil.move(str(f), MERGED / f.name)
            continue
        lid = "L-" + meta["date"].replace("-", "") + "-" + re.sub(r"^\d{4}-\d{2}-\d{2}-?", "", f.stem)[:40]
        block = f"\n\n### [{lid}] {meta['rule']}\n- date: {meta['date']} · skill: {meta.get('skill', '-')} · scope: {meta.get('scope', 'all')}\n"
        if body:
            block += "\n" + body + "\n"
        sup = meta.get("supersedes")
        if sup and f"[{sup}]" in text:
            text = text.replace(f"### [{sup}]", f"### [{sup}] (SUPERSEDED by {lid})", 1)
        print(f"ADD  {lid} -> {target.relative_to(REPO)}")
        if not dry:
            target.write_text(text.rstrip() + block, encoding="utf-8")
            shutil.move(str(f), MERGED / f.name)
    print("Done. If a lesson changes a standing rule, also edit content-studio/SKILL.md section 8a.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
