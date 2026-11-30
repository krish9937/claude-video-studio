# motion-comic template (from the approved momo-truck reel, 2026-11-30)

Read `../../references/playbook-story-motion-comic.md` first: it has the pipeline order, every error and its prevention.

These are the exact scripts of the benchmark build, copied as-is. Paths inside point to `work\momo-comic\`; copy the folder
to `work\<new-project>\` and search-replace `momo-comic`. Things that are story-specific and MUST be rewritten:
- `src/jobs_make.py`: characters, prompt suffixes, shot list.
- `src/vo_gen.py` is not included: write the LINES list for the new script (narr_gen.py / captions.py read it).
- `film/index.html`, `film/film.js`: scenes, beats; keep the helpers (stamp, hflash, inkTear, panel-split, fold with
  pre-mounted pages, captions drawn from tl.time(), every in-line beat reading `VOT.*`).
- `src/geo.py`: per-clip coordinates.
- `serialize.py` persona list + the persona in `work\linkutm-bio-alive\capture\mock-api.js`.

Generic as-is: hf_batch, clip_sheet, clip_prep (ROI per clip!), bundle_ui, voice_search/voice_audition/audition_qa,
narr_gen, noor_continuous (continuous VO, set the voice folder), vo_eval2, captions, anchors, audio_gen, mix +
patch_mix_cues (SFX read VOT), trans_qa, gapcheck, residual, final.ps1 (-w 1 at 4K on the 15 GB laptop).
