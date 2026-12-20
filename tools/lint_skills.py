#!/usr/bin/env python3
"""lint_skills.py - deterministic gate for this skill repo (run before every commit; CI runs it too).

Checks every */SKILL.md we own (third-party folders are skipped):
  - frontmatter present, `name` matches the folder, name <= 64 chars [a-z0-9-], description present and <= 1024 chars
  - SKILL.md line budget (warn > 450 / > 500 spec guideline, fail > 650)
  - every `references/...md`, `scripts/...` and `templates/...` path mentioned in SKILL.md exists
  - knowledge files: freshness report (stale = warning, not failure, unless --strict)
  - no obvious secrets (API-key shapes) in tracked text files we own
Exit 1 on any failure. --json for machines.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OWN_SKILLS = ["content-studio", "reel-maker", "shorts-from-long", "video-studio"]
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
PATH_RE = re.compile(r"`?((?:references|scripts|templates)/[\w\-./]+\.(?:md|py|mjs|ps1|sh|json|html|js|tsx))")
SECRET_RE = re.compile(r"(sk_[A-Za-z0-9]{32,}|sk-[A-Za-z0-9]{32,}|AIza[0-9A-Za-z_\-]{35}|ghp_[A-Za-z0-9]{36})")


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m[1].splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out


def lint() -> tuple[list[str], list[str]]:
    errors, warns = [], []
    for skill in OWN_SKILLS:
        p = REPO / skill / "SKILL.md"
        if not p.exists():
            errors.append(f"{skill}: SKILL.md missing")
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        fm = frontmatter(text)
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not fm:
            errors.append(f"{skill}: no YAML frontmatter")
        if name != skill:
            errors.append(f"{skill}: name '{name}' must equal folder name")
        if name and not NAME_RE.match(name):
            errors.append(f"{skill}: name must be lowercase letters/digits/hyphens, <= 64 chars")
        if not desc:
            errors.append(f"{skill}: description missing")
        elif len(desc) > 1024:
            errors.append(f"{skill}: description {len(desc)} chars > 1024")
        n = text.count("\n") + 1
        if n > 650:
            errors.append(f"{skill}: SKILL.md {n} lines > 650 hard cap (move detail to references/)")
        elif n > 500:
            warns.append(f"{skill}: SKILL.md {n} lines > 500 spec guideline (split detail into references/)")
        elif n > 450:
            warns.append(f"{skill}: SKILL.md {n} lines, close to the 500 budget")
        for ref in sorted(set(PATH_RE.findall(text))):
            ref = ref.rstrip(".")
            base = REPO / skill
            if not (base / ref).exists() and not (REPO / "content-studio" / ref).exists():
                warns.append(f"{skill}: mentions missing path {ref}")
    # secrets in files we own
    try:
        tracked = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True).stdout.split()
    except OSError:
        tracked = []
    for rel in tracked:
        if rel.split("/")[0] in ("hyperframes", "social-media-skills", "tools-sources", "motion-broll"):
            continue
        f = REPO / rel
        if f.suffix.lower() not in (".md", ".py", ".json", ".ps1", ".sh", ".mjs", ".js", ".yml", ".yaml", ".txt", ".env"):
            continue
        try:
            if SECRET_RE.search(f.read_text(encoding="utf-8", errors="ignore")):
                errors.append(f"possible secret in {rel}")
        except OSError:
            pass
    return errors, warns


def freshness(strict: bool) -> tuple[list[str], list[str]]:
    sys.path.insert(0, str(REPO / "content-studio" / "scripts"))
    import datetime as dt
    import freshness as fr  # noqa: E402
    rows = fr.scan(dt.date.today())
    stale = [f"STALE {r['file']} (due {r['due']})" for r in rows if r["days_left"] <= 0]
    return (stale, []) if strict else ([], stale)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="stale knowledge fails the lint")
    a = ap.parse_args()
    e1, w1 = lint()
    e2, w2 = freshness(a.strict)
    errors, warns = e1 + e2, w1 + w2
    if a.json:
        print(json.dumps({"errors": errors, "warnings": warns}, indent=1))
    else:
        for e in errors:
            print("ERROR", e)
        for w in warns:
            print("warn ", w)
        print(f"{len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
