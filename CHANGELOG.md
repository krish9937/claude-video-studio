# Changelog

## 2026-12-20: research pass + self-updating repo
- **Research (6 parallel web passes, sourced + tagged):** new `content-studio/references/now.md` digest (read every job) and
  `ugc-creator-ads-2026.md`, `platforms-2026-update.md`, `editing-trends-2026.md`, `writing-any-format.md`,
  `tools-ai-2026-update.md`. Older Oct files (`platforms.md`, `tools-*.md`, `craft-shortform.md`, `editing-types.md`) point
  to the newer ones, which win on conflict.
- **content-studio SKILL.md:** covers ANY content (carousels, posts, threads, newsletters, plans), freshness gate in §0.1,
  router rows for UGC/creator ads, non-video formats, long-form YouTube; Sora removed; §8a rows "Research vs owner" and
  "AI labels / originality".
- **Cross-agent + self-update layer:** `AGENTS.md` (canonical brief + update protocol), `CLAUDE.md` / `GEMINI.md` /
  `.github/copilot-instructions.md` pointers, `tools/sync-skills.ps1` (→ `~/.claude/skills` + `~/.agents/skills`),
  `tools/lint_skills.py`, `tools/merge_lessons.py`, `content-studio/scripts/freshness.py`, freshness tags on every
  reference, `knowledge/` (lessons inbox, trend snapshots, archive), `content-studio/evals/triggers.json`,
  `.github/workflows/validate.yml` + `maintain.yml` (weekly agent → draft PR when a secret is set).
