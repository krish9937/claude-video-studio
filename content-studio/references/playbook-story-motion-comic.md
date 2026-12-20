<!-- freshness: verified=2026-11-30 ttl=365 topic=playbook-story-motion-comic -->
# Playbook: story-led AI motion comic with real product UI (BENCHMARK, approved 2026-11-30)

**The user called this "one of the best and the most amazing videos you have created".** Reference build: linkutm Link in Bio
"The momo truck that moves every day" (16:9, 3840x2160, 60 fps, 72.6 s). Project: `work\momo-comic\` (all scripts in `src\`,
film in `film\`). Reusable scripts: `templates/motion-comic/`. Use this playbook for any **character story + product reveal**
reel: fictional customer with a real problem -> the product fixes it -> proof -> showcase -> CTA.
**Companion file:** `playbook-story-comic.md` = WHY it worked (story formula, hook, gag density, beat timing). This file = HOW
to build it (pipeline, every error made and how to prevent it, QA gates). Read both.

---

## 1. Why it worked (keep all of these)
1. **A tiny, specific story with a running gag.** Raju's truck moves daily; customers can't find him; Bunty always turns up at
   yesterday's spot (freeze-frame + tumbleweed + boing), then finally makes it first. Humour carries the product beats.
2. **Every story shot moves** (12 Kling 4.0 clips). No still panels. Freeze-frames are used only as a comic device.
3. **One consistent look:** comic-book halftone pop (bold ink, flat cel colour, Ben-Day dots, brand orange/yellow/sky/cream),
   applied identically to every still (one prompt suffix) and every clip (one clip suffix).
4. **The product is REAL:** the app's own renderer serialised into the film (Raju's page, 9 real themes, block picker, QR
   studio, editor rows with tap counts, domain pill) and the real QR (`lnkutm.me/you`) tracked onto the truck sticker.
5. **Motion law fully applied:** 11 different transition designs (panel-split, whip, ink-tear, crane, iris from the QR,
   dive into the phone, card-flip, match-cut sticker->sticker, momo flies into the lens, fold into QR, page sweep),
   5 set pieces, stamps (POP!/BZZT!/SLAP!/POW!) on the exact words, captions in their own comic band.
6. **Three-voice dialogue** (narrator + 2 characters), captions from word alignment, SFX on every visual hit, music bed
   ducked under voice, master -12 LUFS.
7. **Truth rules:** linkutm shows taps/clicks/visitors only; every feature shown exists in the current app.

## 2. Pipeline (the order that worked)
| Step | What | Tool / script |
|---|---|---|
| 0 | Pull skill repo, GPU gate (`nvidia-smi`, `npx hyperframes@0.8.185 doctor`), read SKILL §0/§0m/§0a + brand file | - |
| 1 | Reference sheets: characters (turnaround + expressions), hero object, style frame | Nano Banana Pro 2k 16:9, 2 cr |
| 2 | **QA every sheet for text** (names on clothes, labels) -> 2 cr edit "remove all text" BEFORE reuse | Nano Banana Pro edit |
| 3 | 12 start stills, refs passed with `--image-references` | `jobs_make.py stills` + `hf_batch.py` |
| 4 | 12 clips Kling 4.0 i2v 1080p 5 s (confirm 18.75 cr with `generate cost` using a real JPG) | `jobs_make.py clips` |
| 5 | Contact sheet per clip at 4 fps, mark the CLEAN range (see §3.1) | `clip_sheet.py` |
| 6 | Clean range -> ESRGAN `realesr-animevideov3` x2 -> QR/viewfinder composite -> 4K 24 fps mp4 | `clip_prep.py` |
| 7 | Real app UI: add a persona to `linkutm-bio-alive\capture\mock-api.js`, start mock+Next, serialise pages + editor | `serialize.py`, `serialize_editor.py`, `bundle_ui.py` |
| 8 | Narrator audition FIRST (§3.4), then voices: whole lines, whisper-verified, auto-retake | `voice_audition.py`, `narr_gen.py` |
| 9 | Continuous VO track (one take per line, placed after previous speaker's energy end) | `noor_continuous.py` |
| 10 | Captions from word alignment, sentence-aware 2-4 word chunks; anchor table `film/vot.js` | `captions.py`, `anchors.py` |
| 11 | Music (ElevenLabs Music, 2 takes, check envelope) + SFX (ElevenLabs sound-generation) | `audio_gen.py` |
| 12 | Composition: motion-kit + comic helpers, every in-line beat reads `VOT.*` | `film/index.html`, `film/film.js` |
| 13 | `hyperframes check` -> snapshots at every beat -> 1080p draft -> `trans_qa.py` (+-10 frames per cut) -> `qa.py --comp --motion-spec` | - |
| 14 | Mix (SFX cues also read `VOT`), -12 LUFS, TP <= -1.2 | `mix.py` |
| 15 | 4K60 render **-w 1** -> mux -> `qa.py` on the 4K file -> full-track transcript diff -> Desktop | `final.ps1` |

Credits: plan 261, cap 333.25, actually 283.75 (2 sheet edits/retakes + 1 still retake + 1 clip retake).

## 3. Every error made on this build, and how to prevent it

### 3.1 AI art / clips
| Error | Cause | Prevention |
|---|---|---|
| Bunty's hoodie said "BUNTY" in every still | Nano Banana writes the character name from the prompt onto clothes/labels | QA sheets for ANY text; 2 cr edit "plain, remove all text" before using as reference |
| 6 of 12 Kling clips cut to a character turnaround sheet at ~2.5-3.4 s | `--image-references` with turnaround sheets get spliced into the clip | Frame-step every clip; use only the clean range; for close-ups/props drop the refs (C6 retake without refs = clean 5 s) |
| Scan shot (C7s) had no street context | prompt too product-focused | Retake with the scene described + previous still as ref |
| QR tracked steam / nothing on 2 clips | ROI guessed, not measured | Read a real frame, set the ROI around the blank sticker, rerun; check "sticker frames: N" > 0 |

### 3.2 Composition (HyperFrames / GSAP)
| Error | Cause | Prevention |
|---|---|---|
| Static guard: fonts undeclared | Comic fonts in an external CSS | Inline `@font-face` in index.html; no fallback names like Impact |
| Static guard: template literal in querySelector | `` `[data-blk="${t}"]` `` | Filter `querySelectorAll` results instead |
| Menu blocks "not found" | Capture tagger tagged the whole GROUP with its last child's title | Select structurally (`closest("[data-blk]")`, `.min-w-0` items) and verify in a snapshot |
| Panel morph never applied (empty panels) | A t=0 "driver" tween with onUpdate renders BEFORE later tweens, so it read stale proxies | Compute per-frame values from `tl.time()` + `gsap.parseEase`, never read later tweens' proxies in the driver |
| Whole page-turn frame BLACK in capture | 3D `rotationY` on a full-frame scene | Use a 2D sweep (x/y/rotation + motion blur) |
| Panel-split strips invisible | Strips lived in scene A, scene B had higher z-index | Raise the outgoing scene's z-index for the transition |
| Momo fly-into-lens invisible | GSAP transform on a root `<svg>`; then the next scene covered it | Wrap SVG in a div; keep the source scene on top until the object fills the lens |
| `shatter`/`foldInto` lost the real page | Clones drop shadow roots | Custom fold with pre-mounted page copies per strip |
| Feet mini-panel black | `<video>` window had no poster | Add a freeze image under every video window |
| animation-map crashed | Tailwind selectors (`text-[0.85em]`) are invalid CSS | Fixed in `animation-map-sampling.mjs`; also needs `HYPERFRAMES_SKILL_PKG_VERSION=0.8.185` + `PRODUCER_HEADLESS_SHELL_PATH` |
| 4K gate failed (1.37 s freeze) after 1080p passed | 4K motion_qa threshold is stricter | Keep camera idle/handheld running through every freeze; run the gate on the draft as if 4K |

### 3.3 Voice
| Error | Cause | Prevention |
|---|---|---|
| Take evaluation garbage | ElevenLabs dialogue `voice_segments` times are loose | Evaluate by GLOBAL script<->whisper token alignment (difflib) |
| Bunty line mumbled | v3 variance | Swap WHOLE lines from another take at energy-silence, 10 ms fades; stop at 3 takes |
| Narrator sounded British + flat (user complaint) | Indian voice on v3 dialogue at stability 0.5; my numeric QA can't hear accent | Audition by ear FIRST (§3.4); Indian voices -> multilingual v2 expressive (stab .35 / sim .9 / style .65 / boost) |
| Two narrators audible on line 1 (user complaint) | Erase slice started at a negative index (line at 0 s) -> nothing erased | `max(0, ...)` on every slice; after any swap check corr(old,new) ~0 per replaced line, 1.00 on untouched lines |
| Voice "stuck" ~1 s mid-sentence (user complaint) | New VO split into caption chunks pinned to the OLD voice's cues | Never time a voice to old cues. One continuous take per line; retime the picture (captions + `VOT` beats + SFX) to the voice |
| Raju's "Done." masked by the narrator | Next line placed by whisper word ends (early) | Place each line after the previous speaker's ENERGY end + 0.1 s; transcribe the full VO track and diff vs script before rendering |
| v2 said "Unlink" / "struggle" | Fused words / slurs | Whisper-verify every line with auto-retake; pause in TTS text only ("One... link") |

### 3.4 Narrator audition (do this BEFORE the full VO)
- Shared library search: `GET /v1/shared-voices?gender=female&accent=indian&language=en&sort=usage_character_count_1y`.
- 5-6 voices x {v3 stability 0 + tags, multilingual v2 expressive} + 1 Gemini directed take, same 3 sentences (hook, gag, CTA).
- Pre-check numerically (words, tags read aloud, pitch range), then the USER picks by ear.
- This reel's winner: **Monika Sogam - Deep and Natural, `2zRM7PkgwBPiau2jvVXc`, multilingual v2.**

### 3.5 Machine / render
| Error | Cause | Prevention |
|---|---|---|
| 4K render killed twice (low memory) | `-w 2` on 15 GB; the 4K encoder alone holds ~3 GB | 4K `-w 1` on this laptop; only `-w 2` with >= 8 GB free |
| Background render killed while idle | Claude Code memory reaper | If it repeats: run in foreground with `! powershell -File ...final.ps1`, or start Claude Code with `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1` |
| Mix peaked -0.8 dBTP | limiter ceiling too high after VO change | `alimiter=limit=0.78:level=0`; re-measure after EVERY remix |
| No partial render in HyperFrames | - | Every late fix = full re-render (~25 min): run all gates on the draft first |

## 4. QA gates (all must pass before Desktop)
1. Art: contact sheet + 100 % crops; no text, no brand logos, 5 fingers, blank sticker in AI art.
2. Clips: frame-stepped clean range per clip; QR composite verified on frames.
3. Voice: every line word-perfect (whisper, auto-retake); full-track transcript = script in order; corr check after swaps;
   longest pause inside a sentence < 1 s; **user approved the narrator by ear**.
4. Motion: `qa.py --comp --motion-spec` PASS (0 frozen, 0 dead zones, >= 4 designs, none > 35 %).
5. Transitions: `trans_qa.py` +-10 frames per cut: no blank, black, jump or ghost frames.
6. Final 4K: decode frame count, -12 LUFS +-0.5, TP <= -1.2, sharp 100 % crops, then copy to Desktop (only file there).
