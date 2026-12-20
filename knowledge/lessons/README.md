# Lessons inbox (how any agent records what it learned)

During or after a job, when the user corrects you or you hit a gotcha, write ONE file per lesson to
`knowledge/lessons/inbox/YYYY-MM-DD-short-slug.md`:

```
---
date: 2026-12-20
skill: content-studio
target: content-studio/references/production-lessons.md
rule: Never put captions over the product UI while it is being demonstrated.
supersedes:
scope: all
---
Evidence: user feedback on <project> v2 ("text covers the app"); fixed by moving captions to their own band.
```

Then run `python tools/merge_lessons.py` (appends with a stable `[L-...]` id and moves the file to `merged/`).
If the lesson changes a standing rule, also edit the matching row in `content-studio/SKILL.md` §8a with the date.
Never delete old rules: mark them superseded or move them to `knowledge/archive/` with a reason.
