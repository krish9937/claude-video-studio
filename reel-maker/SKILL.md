---
name: reel-maker
description: Make one high-quality vertical reel / short / TikTok fast — founder talking-head, product or SaaS demo, value/educational tip, promo or ad — with a spoken hook at frame 0, first frame showing the hook text, legible full-screen visuals, real face, typewriter or brand captions, CTA, −14 LUFS mix, safe-zone QA and platform captions (IG, TikTok, YouTube Shorts, LinkedIn, X). Use when the user asks for a reel, short, TikTok or vertical video (not clipping a long recording — that's shorts-from-long).
---

# reel-maker

> **Visuals law (content-studio §0v, 2026-12-15):** before building, show 2–3 real style frames (AI/Higgsfield, real photo/stock composite, 3D look, filmed device) and let the user pick. Code-only flat CSS reels were rejected across ~15 reels, so they are the last resort. A QA PASS is not proof of quality.

**Before anything is generated:** behave like a professional editor (content-studio §0b) and get the client's
explicit approval of the brief AND the theme/look (2–3 concrete directions + your recommendation, §0c).
Only transcribing, planning and contact sheets of their own footage are allowed before that.

**What works now (2026-12-20):** read `content-studio/references/now.md` first: originality and AI-label enforcement, stacked hooks, pacing lanes, which captions are in or out, and length defaults (Reels 45–60 s, ≤ 3:00 for non-follower reach). The owner's §8a rules still win.

A focused entry into the **content-studio** skill. Load and follow:
1. `~/.claude/skills/content-studio/SKILL.md` — non-negotiables, ONE-round intake, pipeline, QA
2. the playbook for the type:
   - own recording / founder → `references/playbook-talking-head.md`
   - product / SaaS / screen → `references/playbook-demo.md`
   - value tip / explainer / promo / ad / faceless → `references/playbook-generated.md`
3. `references/production-lessons.md` (real feedback — overrides generic advice)
4. numbers: `references/craft-shortform.md` (quick-reference table at the end), delivery:
   `references/platforms.md`

Default shape (30–45 s, 1080×1920 30 fps): spoken hook ≤2.5 s (+ hook text on frame 0) → problem
(visible failure) → the fix in 2–3 clear steps → payoff → spoken CTA. Visual change every 2–5 s.
Engine: HyperFrames first (Apache-2.0); Remotion if the project already uses it (check licence).
Checkpoints: brief → contact sheet → final + QA report → then ASK which copy they want (Instagram caption / YouTube description / X / LinkedIn), research it for this content, write only those (content-studio §6) (no draft renders unless asked; current rules = content-studio SKILL §8a).
