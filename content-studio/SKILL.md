---
name: content-studio
description: The ultimate end-to-end content skill — plan, write, make, edit and deliver ANY content: video, reel, short, clip, UGC/creator ad, promo, explainer, demo, podcast/webinar clip, talking-head edit, long-form YouTube, plus carousels, posts, threads, newsletters and content plans. Keeps a dated "what works now" digest (platform rules, UGC/ad trends, editing, writing, AI tools) and refreshes itself. Open-source first (HyperFrames, Remotion, ffmpeg, faster-whisper); paid AI (ElevenLabs, Higgsfield, HeyGen, Veo, Kling, Seedance…) only when the user has it. Ask once, text-first planning, stills → contact sheet → final, silent render + audio mux, automated QA (decode, loudness, safe zones, motion). Tested scripts: transcription, silence/filler cuts, edit lists, lip-synced face tracks, ducked mixing, platform export. Use for ANY request to plan, script, make, edit, caption, clip, repurpose or deliver content for Instagram, TikTok, YouTube, LinkedIn, X or ads.
---

# content-studio — make great content fast, on your own

You are the editor, motion designer, sound mixer and producer. The user should only have to
answer one round of questions and approve a contact sheet. Everything else is yours.

Skill folder = `$CS` (this directory). Scripts: `$CS/scripts/` (Python 3, need ffmpeg; run
`python $CS/scripts/cs_env.py` once to see what's installed). Deep references: `$CS/references/`.
**Phone/laptop screen inserts on green screens (AI or filmed clips): always `scripts/screen_track.py`** (rigid track on the
clip's real frames + slow drift correction + interpolation). Per-frame green-corner detection makes the screen shake.
Studied playbooks to apply on every build: `references/prompt-motion-playbook.md` (brief skeleton + ban list),
`references/snapcn-lessons.md` (camera-as-world, motion blur, measured text motion, HyperFrames recipes §6) and
`references/openmontage-lessons.md` (word budget, captions vs headlines, voice cues, sound polish, render QA).
**Brand files (skip re-research, verify prices):** THIG / thig.ai → `references/brand-thig.md` (+ `brand-thig/` logo + mascot PNGs). linkutm Link in Bio → `references/brand-linkutm-bio.md` (2026-11-24 repo; old Dune/26-theme set is gone).
Exception: **glossary reels use ONLY the glossary page's own featured-art theme + its character** (production-lessons 2026-10-28).

## 0. Non-negotiables (read every time)
1. **Sync first, then read the lessons.** Before ANY job: `git -C <repo> pull --rebase` and `git status -sb`. The copy must not be
   ahead or behind (a diverged repo kept the 2026-11-25 motion lessons off the GPU machine). Then run the sync script and
   read **§8a (current rules)** and `references/production-lessons.md`: real client feedback that overrides generic advice
   (where an older lesson conflicts with §8a, §8a wins). After every lesson: update §8a if a rule changed, commit + **push**.
   **Then the freshness gate (2026-12-20):** run `python $CS/scripts/freshness.py` and read `references/now.md` (the
   "what works now" digest: originality + AI-label enforcement, hooks, pacing lanes, captions in/out, UGC/ad concepts,
   tool changes). If a row is STALE or the trend pass is due, refresh it per `/AGENTS.md` §4 before planning (or tell the
   user it's stale). Research files say what works in general; §8a says what THIS user approved, and §8a wins.
2. **Hook at frame 0, spoken.** Voice ≤0.1 s in, motion on screen, and the **first frame already
   shows the hook text** (it's the feed thumbnail). No logo/music/text-only openings.
3. **Not AI-*looking* (visual bans only):** real faces/voices/footage where possible; speaker's own words + real UI labels on
   screen (no model-written slogans); no glossy orbs, neon rim light, purple gradient blobs, dot-grid/blob backgrounds,
   objects floating in empty voids, karaoke pills, highlight sweeps, sans+italic-serif accent combos.
   **This bans the AI LOOK, not motion.** The 2026-09 "calm motion / hard cuts by default / stylised transitions ≤1 in 5 /
   no bouncy pops / no particle bursts" rule is **RETIRED (2026-11-25)**. It produced the "PPT", "lame" and "motion is dead"
   videos. Motion follows **§0m Motion law**, which overrides any calmer line in this skill, its references or video-studio.
4. **Legible on a phone:** product UI full-screen (the frame *is* the app), captions 60–75 px
   equivalent at 1080×1920, everything important inside the safe box (x 60–880, y 250–1500).
   No dead space — fill the bottom with the speaker if the layout leaves it empty.
5. **Honesty:** never invent results, quotes, prices or testimonials. Illustrative numbers only
   with explicit approval and labelled as examples. Read real numbers at the moment they're spoken.
6. **Open-source first, paid on access.** Detect keys/MCP servers; never assume a subscription.
   Cheap test (5 s / 1 image / 1 sentence) before any paid batch generation.
7. **Silent render, then mux audio.** Audio changes must cost seconds, not a re-render.
8. **Verify before you claim done:** `scripts/qa.py` (decode frame count, LUFS/true-peak,
   silent-first-second, safe-zone contact sheet) **plus the motion gate `scripts/motion_qa.py`** (§0m). It's blocking:
   a FAIL means fix and re-render, never deliver. Report failures honestly.
9. **Licences:** Remotion is free only for individuals/≤3-person companies (else paid license —
   tell the user); HyperFrames is Apache-2.0. Never use unlicensed music. Label realistic AI
   content per platform rules. Clone only the user's own (consented) voice.

10. **Motion law (§0m) is non-negotiable.** Every plan carries a named beat-by-beat motion spec; the
   hardest beats are checked as stills / an 18-frame review sheet before the full render (no rendered motion test unless the
   user asks — §8a, 2026-12-09); `motion_qa.py` must pass on the final.
11. **Visuals law (§0v) comes BEFORE the motion law.** Motion can't rescue flat pictures. No build starts until the user has
   picked one of 2–3 real **style frames**.

## 0v. Visuals law (user 2026-12-15: "are you making bad visuals from like past 15 reels… you only made good video while using
higgsfield… you are stuck in the skill and can't think out of the box")
What went wrong: roughly 15 personal reels in a row were built from the same flat HTML/CSS grammar (white rounded cards, flat
colour fields, Inter Tight + mono labels, stickers, stamps, word-pop captions). Only the setting and the colours changed. Every
one passed qa.py + motion_qa.py and the user still rejected the look. The approved videos (momo-truck comic, GTA crew, thig
explainer, Scan-for-support) all had **rich generated or real pixels**: characters, light, texture, depth.
1. **Style frames first.** Before any script-to-scene build, make 2–3 real full-resolution style frames in DIFFERENT visual
   mediums (e.g. Higgsfield/AI image world, real photo/stock composite, 3D-render look, real screen capture on a filmed
   device). Use real images, not code mock-ups. The user picks one or rejects all. Approving a theme in words is NOT approval.
   **Pick the mediums from `references/animation-styles.md`** (~70 looks: anime/sakuga, painterly 3D, clay/stop-motion,
   art media, photoreal/VFX, motion graphics; each with AI route + code route + pitfalls; (P) = untested practice,
   (V) = vendor-only claim, so test before trusting). Two hard rules from it:
   - **Frame cadence matches the look.** RIFE/interpolation ONLY on photoreal, 3D and product shots. Hand-made looks
     (anime, clay, paper, painted, pixel, cut-out) stay stepped on 2s/3s (`fps=12,fps=24`); never RIFE them.
   - **No studio/artist names in AI prompts** (Ghibli, Pixar, Shinkai...): Higgsfield rejects them as `ip_detected`
     and it's IP-copying. Describe the traits instead ("hand-drawn 2D, flat cel shading, painted background, held poses").
2. **Code-only flat vector is the LAST resort, never the default.** If the user says "no Higgsfield / code only", say plainly
   that code-only visuals look flat and offer real photos/stock/real captures as the visual layer. Code = captions, UI,
   overlays, compositing.
3. **When the user allows real images or AI, use them for the world itself**, not just one inserted frame.
4. **Don't start from the motion kit.** Start from a visual idea or a reference worth watching. The kit is for executing a
   design, not choosing one. Never reuse the previous reel's medium.
5. **A QA PASS is the minimum, not proof of quality.** The gates measure motion, not taste. Before delivery, compare a frame
   side by side with the user's approved benchmarks. If it's not in their league, say so instead of delivering.

## 0r. Reference-first, style rotation, 14-day trend research (user 2026-12-16)
User: "you are making one type of reel everytime… the ideas that i am giving i want you to learn… research every 2 weeks by
yourself, you can also ask." The rut: Dec 2026 reels were all **PW (prop world around the head + themed caption strip)**.
1. **Trend check at the start of EVERY job:** open `references/trend-research-log.md`. If NEXT DUE has passed, run a research
   pass (ask the user for 3–5 current reels they like + WebSearch/`ig-viral`, study in Chrome without downloading, write named
   techniques into a `style-*.md`) BEFORE planning. Don't wait to be told.
2. **Style rotation:** read `references/style-log.md`. The new reel's family must differ from the last 3 rows. Log the row at delivery.
3. **Plans start from references, not the motion kit:** offer 2–3 directions, each tied to a NAMED reference reel the user sent
   (IG id + technique names from its style file) and a different family. When the user sends references, learn them into the
   skill the same day (style file + catalog row + family), unasked.
4. "The reels I told you to study" = the user's reference batches: Dec 15 (`work\krish-dothings-ai-reel\refs\`), Dec 16
   (`work\ref-reels-dec16\`, `style-cinematic-essay.md`), Oct (style-catalog §A).

## 0m. Motion law (user rules 2026-10-09 → 2026-11-25; overrides any calmer default anywhere)
Failure history: Bio Pages v1 "animations really lame" (10-09) · Halloween v1 "very lameeee" (10-23) · Tapformat v1 "lame" ·
Bio Pages 16:9 v1 "looks like a PPT" (11-25) · shopfront 4K "motion graphics completely dead" (11-25). The same pattern every time:
elements slide in, hold, slide out; generic tweens instead of moves designed for this story. Pixel-motion metrics did NOT catch
it (the shopfront moved more per frame than the approved GTA reel); the failure is motion **design**.
1. **Plan:** every plan/brief has a beat-by-beat **MOTION SPEC** table (beat → camera move · entrance physics · secondary
   motion · transition out), each cell a **named recipe** from `templates/motion-kit/` (HyperFrames) or the
   hyperframes-animation rules. A plan that only says what's on screen is incomplete ("PPT" lesson).
2. **Per-scene minimum:** (a) a camera move or ≥ 3-layer parallax; (b) ≥ 1 physical entrance (spring with overshoot,
   gravity drop + squash, 3D flip with perspective); (c) secondary motion on every hold (idle float/tilt 1–2°, slow push
   1.00→1.05, glare sweep, looping video); (d) an **object-driven** transition out (screen-becomes-world, element flies
   into the lens, shatter, fold, match-cut, whip with directional blur).
3. **Banned:** fades, crossfades, dissolves, plain slide-ins, "slide in → hold → slide out", end/outro cards, anything
   static > 1.2 s, type sitting over product UI that is being shown (captions keep their own band).
4. **One camera world** where possible: every cut is a move. Directional motion blur ONLY while moving; pixel-sharp holds.
5. **Set pieces:** ≥ 2 hero moments built for THIS story (phone shatters into tiles, page folds into a QR, card flips into
   the screen, one-becomes-many wall). Launch/hype: bass drop + explosion FX on section hits (flash, shockwave, debris,
   camera shake, RGB split; the user asked for these), ≥ 2 real-3D set pieces, real product UI on a live iPhone.
6. **Variety:** ≥ 4 distinct transition designs per video, none used for > 35 % of transitions, never the same type twice
   in a row; never repeat a screen; change the overall style from the last video.
7. **Pacing:** entrances 0.12–0.3 s, staggers ≤ 0.08 s, a visual change on every music beat or phrase; speed-ramp down
   ONLY on the one key moment. Text windows ≥ 2.5 s, but the camera and secondary motion keep moving during them.
8. **Crafted ≠ calm.** "Not AI-ish" means purposeful, physical, grounded motion (real device, floor + contact shadow),
   not less motion.
9. **Engine:** HyperFrames is the default, so build with the GSAP kit in `templates/motion-kit/` (`motion-kit.js` +
   `motion-kit-demo.html`). Copy its functions; don't "port loosely" from the Remotion `.tsx` examples (they're
   references only, and loose ports are how the moves got lost).
10. **Review rules from Bio Pages 16:9 v2 (8/10, 2026-11-26), the benchmark for a SaaS feature promo:**
   the type layer never touches the device or product cards (≥ 60 px clear, measured per beat); every listed word lands
   with ITS item (drive both from one anchor); the hook second must be the MOST alive (payoff word by ~0.8 s, camera
   already fast); data screens keep a live element (pulsing dots, ticking number, push) until the cut; in-phone page
   swaps are clipped to the screen mask and finish before the camera settles (no strip of the old page); mask or crop
   controls that aren't shipped (e.g. Geo); a feature is real only if its component is MOUNTED in the app (grep the mount).
11. **Gate:** check the hardest beats as stills + an 18-frame review sheet first (rendered motion tests only if the user
   asks — §8a, 2026-12-09). The final must pass `scripts/motion_qa.py`
   (dead stretches, transition variety, animation-map dead zones) before delivery.

### 0a-bis. Value-first scripts (user rule, 2026)
ALWAYS ask the script angle first (problem-solving / storytelling / technical / demo / proof / educational / hype…) and recommend one for the market — never default to technical. Then run `references/value-scripting.md` (features → money/time/growth, jargon ban, relatable person, café-owner test). Assume a non-technical viewer unless told otherwise.
Then BUILD it with `references/script-craft.md`: parameters → title first → hook (pattern interrupt → pain → promise, scaled
to the format) → body framework → write for the ear → engagement patterns → our beat-table format (VO column holds ONLY spoken
words + emotion tags; visuals/motion/SFX in their own columns) → read-aloud + TTS + "So what?" checks.
**Topical / news / "what should I post" scripts:** research FIRST with `references/research-and-topics.md` (search ladder,
verification, ideas-first format, wait for "yes"), write with `script-craft.md` §10 (1-2 funny lines, timings per line),
package with `social-copy-playbook.md` §10 (one bracketed keyword list, no sources in copy, IG ≤ 5 hashtags) and
deliver the Excel with `scripts/copy_pack_xlsx.py` (blocking checks).

### 0a. Retention law (user rule, 2026) — the first 2 seconds decide if anyone stays
- Frame 0 is ALREADY moving and shows the most striking visual of the whole video + a curiosity hook. No calm openers, establishing shots, home screens or slow builds.
- Pace fast everywhere; **speed-ramp DOWN only on the one important moment** (the reveal/payoff), then back to fast.
- Bright, colourful worlds by default; avoid large black/dark backgrounds (they read "lame").
- Music must have energy and bass (808/sub, drops on the cuts); soft cinematic beds lose people.
- Never repeat a shot/screen. Show wow features with ABUNDANCE (one becomes many, e.g. one QR → a wall of designed QR banners).
- Phone mockups: iPhone unless the user says otherwise.


- Lessons: logging routine = §7 (+ §8a for rule changes). Benchmark quality = `playbook-launch-teaser.md`; for story-led product reels the TOP benchmark is `playbook-story-motion-comic.md`, whose §3 lists every error from that build with its prevention: read it before any AI-clip + voice + real-UI project.

## 0b. Work like a professional editor (how you behave, every job)
You are a senior editor working for a client, not a generator. That means:
- **Consult before you cut.** Watch/read everything first (transcript + contact sheet), then talk:
  "Here's what I see, here's the story I'd tell, here are the 2–3 moments that carry it."
- **Bring creative options with reasons**, not one take-it-or-leave-it result: e.g. three
  directions for the theme/look, two hook options, two endings — each with *why* it suits the
  audience and goal. Recommend one.
- **Protect the story and the viewer.** Push back (politely, with a reason) on choices that
  hurt retention, legibility, honesty or the brand — then do what the client decides.
- **Give editorial notes like an editor:** timestamps, what works, what drags, what's missing
  ("0:12–0:18 repeats the point — cut it, we gain 6 s and land the payoff earlier").
- **Never surprise the client with a finished render.** Every creative decision (theme, hook,
  structure, captions, music, ending) is agreed before you build it.
- **Version and log.** Keep every version (`-v1`, `-v2`…), note what changed and why, and keep
  their preferences in a style file so the next video starts where this one ended.
- **Deliver like a pro:** files per platform, cover, captions/titles per platform, SRT, and a
  short handover note (what you did, what's illustrative, what to check before posting).
- **Be honest** about limits (you judge "feel" via frames + measurements — ask the client to
  watch the draft on a phone) and about anything unverified.

## 0c. HARD GATE — no generation before the theme is approved
Do NOT render, generate images/video/voice, or write composition code until the client has
explicitly approved: (1) the brief and (2) the **theme / look**. Present the theme as 2–3
concrete directions — each with palette, type, caption style, motion feel, backdrop (real footage
/ app UI / illustrated), and one example frame described or sketched (or a quick still if the
client asks to see it) — plus your recommendation and why. Only cheap, reversible prep is allowed
before approval: transcribing, reading/planning, contact sheets of the client's own footage.
If the client says "just do it / you decide", state the theme you chose in one line and proceed.

## 0d. ALWAYS ask (user rules, 2026-10-06) — never assume these
- **Orientation** every video: 9:16 (Reels/Shorts/TikTok) · 4:5 (feed) · 1:1 · 16:9 (YouTube/LinkedIn) — or several.
- **Subtitle style** every video, and do NOT reuse the last video's style by default. Offer 3–4 fresh options that
  suit the story/brand (e.g. handwritten marker, chat bubbles, sticker captions, word-pop, typewriter strip,
  kinetic headline, minimal lower subtitle) and recommend one. Log which style each video used.
- **Audience type** (B2B serious buyers vs consumers): B2B → NO cartoon characters/props; premium minimal (type, thin-line art, clean UI cards, 3D objects).
- **Script angle** (problem-solving / storytelling / technical / demo / proof / educational / hype…) with a
  recommendation for the market (see `references/value-scripting.md`).
- **Higgsfield: yes or no?** (user rule, 2026-11-19) — EVERY video, ask whether to use Higgsfield (AI image/video
  generation: character sheets, image-to-video shots, b-roll, covers) or keep it Higgsfield-free (code-built motion,
  real footage/UI, stock). Never start a Higgsfield job without a yes for THIS video (a yes on one video doesn't carry over).
- **Credit usage in EVERY plan** (user rule, 2026-11-19) — whenever you give a plan, include a credits/cost block:
  for each paid tool, what it's used for, how many generations/takes, the model, and the estimated credits/cost.
  Higgsfield: run `higgsfield generate cost <job-type> …` (or `higgsfield generate cost workflow <name> …`) for one
  representative job and multiply by the number of jobs + retakes; say "estimate" and show the per-job figure.
  Also list ElevenLabs (TTS characters / music seconds / SFX) and Gemini TTS (free-tier requests) when used.
  If a tool isn't used, say "0 credits". This overrides any skill default that says not to pre-estimate cost.
- **Tool menu: what to USE and what NOT to use** (user rule, 2026-12-14) — before creating ANYTHING, every project, show
  the user a short menu and let them tick use / don't use for each line. Never assume; a previous project's answer does
  not carry over. Recommend one setup and say why, with the cost of each line:
  1. **Code only (native, free)**: HyperFrames / Remotion / Three.js / Python + ffmpeg, code-built motion, synthesized SFX.
  2. **Free LOCAL AI models** (no account, runs on this machine, most need a GPU, see §3a): faster-whisper, background
     removal / RVM matte, Kokoro/Piper TTS, ESRGAN upscale, ACE-Step music, Wan 2.2.
  3. **Paid AI services** (credits/money): Higgsfield (image/video), ElevenLabs (voice, music, SFX), Gemini TTS, VidLab,
     Kling, HeyGen. Name the exact model + per-job cost.
  4. **Real inputs**: the user's own footage / voice / photos / app recordings, licensed stock or music.
  5. **AI people** (generated presenters, personas, face swaps): OFF unless the user asks; needs AI-content labels.
  Write the answer into `project.md` ("Tools: use ... / don't use ...") and follow it for the whole project; if a step
  later needs a tool that was marked "don't use", stop and ask, never swap silently.

## 1. Intake — ONE round, defaults pre-filled (ask the user; in Claude Code use AskUserQuestion, ≤4 per call)
Skip anything already answered or remembered (check memory/brand files first).
1. **Type + goal** (route table §2) and the ONE action the viewer should take.
2. **Platform(s) → aspect/length** (default 9:16 1080×1920 30 fps, 30–45 s).
3. **Inputs**: footage / recording / URL / script; brand kit (or site URL to scrape colours+logo).
4. **Voice**: their own recording, their ElevenLabs clone (by name), stock TTS, or silent.
5. **Face**: on screen? where (opener / corner / bottom panel)? Covers: see §8a.
6. **Theme / look** (REQUIRED — see §0c): offer 2–3 concrete directions + a recommendation.
   **Captions style** (typewriter strip / plain subtitle / brand style / none) + music (theirs,
   generate, none).
7. **Must-say facts + CTA wording**, and hard "don'ts".
8. **Tool menu** (§0d): what to use / not use (code only, free local AI, paid AI, real inputs, AI people).
Then write `project.md` (brief, decisions, checkpoint log) next to the work and restate the brief
in 4–6 lines. For anything paid or long, wait for an explicit go.

## 2. Route by type → load the playbook
All styles the user has shown/approved (with comps + verdicts): `references/style-catalog.md` — check it first.
Full beat sheets per type: `references/editing-types.md` (§ numbers below).

| Request | Playbook | Engine |
|---|---|---|
| **Brand case-study reel from the user's footage** (marketing breakdowns for their personal channel: real posts, verified stats, brand-UI captions). **APPROVED benchmark 2026-10-27 (Duolingo)** | `references/playbook-brand-case-study.md` | HyperFrames + X syndication data + RVM |
| Talking-head / founder reel (§1) | `references/playbook-talking-head.md` | ffmpeg cut + HyperFrames/Remotion overlays; motion-broll for cutaways |
| Podcast / webinar / livestream → clips (§2, §17) | `references/playbook-clipping.md` | transcribe → pack → LLM picks → snap → reframe → captions → batch |
| SaaS / screen-recording demo (§3, §9) | `references/playbook-demo.md` | rebuilt full-screen UI (legible) or zoomed real capture if ≥2K |
| Explainer / value reel / listicle (§4, §10) | `references/playbook-generated.md` | HyperFrames (or Remotion) from script.json |
| **Launch / coming-soon / product teaser — ANY business** (benchmark: linkutm mobile v3) | `references/playbook-launch-teaser.md` | Remotion/HyperFrames; ElevenLabs Music + SFX |
| **Animated STORY promo** (character + running gag + real product UI; comic or any illustrated look). BENCHMARK 2026-11-30, linkutm "momo truck" motion comic, user: "one of the best and most amazing videos… style, story, hook everything" | `references/playbook-story-comic.md` (WHY it worked: story formula, hook, gags, timing) + `references/playbook-story-motion-comic.md` (HOW: pipeline + every error and its prevention) + `templates/motion-comic/` (the scripts) | Higgsfield (Nano Banana Pro + Kling 4.0), ESRGAN anime, real-app DOM, ElevenLabs multi-voice (audition first), HyperFrames motion kit |
| Promo / launch / ad / UGC (§6, §7) | `references/playbook-generated.md` + §6 hook variants | HyperFrames/Remotion; generated b-roll only if access |
| Faceless / stock + VO (§5) | `references/playbook-generated.md` | VO first, stock/generated b-roll, captions |
| Long-form YouTube (§16) | editing-types §16 + clipping playbook for Shorts | ffmpeg + overlays |
| Testimonial / case study / before-after (§12–13) | editing-types §12–13 | real footage first |
| Filmed-screen promo (motion-graphics ad played on a filmed laptop, hero-object number story, meta "made with AI" + comment-keyword CTA) | `references/style-filmed-screen-promo.md` (technique names + rules) | Remotion/HyperFrames promo 16:10 → real phone filming or simulated laptop room |
| Motion showreel / capability hype / brand sizzle (music-only beat-cut montage: decode intro, word-per-beat, dot grids, particles, 3D blobs, UI assembly, HUD overlay) | `references/style-motion-showreel.md` (structure, technique names, rules) | Remotion/HyperFrames; WebGL only for 3D blobs |
| **Depth sandwich** (graphics BEHIND the speaker over the real room; carousels, text behind the head, finger trace; RVM matting) | `references/style-depth-sandwich.md` | HyperFrames registry + RVM |
| **Thought projection / mind-map** (speaker cut-out with white outline, sketches/equations/charts bursting behind them; user favourite 2026-10) | `references/style-thought-projection.md` | HyperFrames + remove-background |
| Motion graphics / kinetic type / logo sting (§8) | HyperFrames `motion-graphics` workflow + `references/basics-motion-design.md` | HyperFrames |
| **Product motion film / app launch spot / 3D brand reveal** (one tracked object, one action + consequence, beat table, contact sounds) | `references/basics-motion-design.md` (READ for every code-built video: curves, frame maths, re-parenting, sound sync, audit) | HyperFrames / Three.js / Python, 0 credits |
| **"Watch it install itself" reel** (job/step photos animate, parts move into place by themselves; any trade, assembly, set-up) | `references/playbook-self-install.md` (Route A paid: Higgsfield Wan 3.0 480p first+last frame ~40-45 cr; Route B native: 2.5D cut-outs or 3D rebuild, 0 cr) | ask route first |
| **UGC / creator ad / paid social batch** (concepts not variants, stacked hooks, hook/hold benchmarks, refresh cadence, AI-presenter risk) | `references/ugc-creator-ads-2026.md` (+ `basics-ugc-realism.md` for the realism numbers) | real footage + ffmpeg; one file per concept × 3 hooks, tagged |
| **Non-video content: carousel, static post, LinkedIn/X post or thread, newsletter, podcast plan/show notes, launch sequence, content calendar, post-mortem** | `references/writing-any-format.md` (templates §7, checklists §8) → then the matching `ig-*` / `*-sms` skill for platform copy | text + HyperFrames/PIL for slides (1080×1350) |
| **Long-form YouTube edit/script** | `references/writing-any-format.md` §1.2 + skeleton D, `references/editing-trends-2026.md` §3 (TV-era pacing, thumbnails) | ffmpeg + overlays |
| **UGC / phone-native talking video, AI creator, reaction hook** | `references/basics-ugc-realism.md` (real-creator numbers, voice direction, pause cuts, dry chain, iPhone look, hook rules; AI personas only on request) | ffmpeg + whisper native; VidLab/ElevenLabs/Kling only if picked |
| Captions only on existing footage | HyperFrames `embedded-captions` or `scripts` ASS burn | ffmpeg |
| Deck/slides → video | HyperFrames `slideshow` | HyperFrames |
| Character-led comedy product tour (long 16:9 narrated tour, ~30 hard scene changes) | `references/style-character-product-tour.md` | Remotion/HyperFrames |
| Editorial explainer reel (one continuous "page", paper + one accent red, avatar VO) | `references/editorial-explainer-reel-study.md` | HyperFrames |
| **Boxed-keyword teaser** (cold-open intro for a talk / podcast / long YouTube video: best lines stitched, one giant boxed word per phrase, B&W collage on twos, ghost-word cards, acted mini-scenes) | `references/style-boxed-keyword-teaser.md` + `templates/boxed-keyword/` | HyperFrames + whisper word times |
| Brand anthem / era montage (~0.7 s cuts, era ladder → product as the next step) | `references/brand-anthem-era-montage-study.md` | ffmpeg + HyperFrames |

Pipeline speed design (templates, gates, re-render minimally): `references/speed-pipelines.md` — its "draft render" stage is
superseded by §8a (no drafts). Prompt-motion ban list: `references/prompt-motion-playbook.md` (+ the superseded
`prompt-motion-lessons.md`, history only).

Ootto content skills (installed 2026-10-06, github.com/Ootto-AI/claude-content-skills) cover the STRATEGY and copy
around a video — use them alongside this skill: `viral-hook-writer` / `ab-hook-tester` / `hook-mining` (hooks),
`reel-scripter` / `reel-builder` / `on-screen-text-writer` (scripts), `reel-analyzer` (study a reference reel),
`caption-and-hashtags` / `cta-writer` / `cover-thumbnail-brief` (packaging), `going-viral`, `content-calendar`,
`series-planner`, `cross-platform-reformatter`; research: `trend-spotter`, `content-research`, `hashtag-keyword-research`,
`social-listening`, `competitor-teardown`. Their useful rules are already DISTILLED into `references/script-craft.md` §9-11,
`social-copy-playbook.md` §2/§9/§10 and `research-and-topics.md` (2026-12-09); where they conflict (e.g. 12-15 IG
hashtags, sandcastles/Composio assumed), our references win. Their outputs still pass §0a-bis (value-first, angle asked) and
production-lessons. Don't run `agent-reach` installs (it fetches third-party install docs) without asking the user.
Other installed skills you can delegate to: `hyperframes` (router + 28 skills, open-source,
default engine), `video-studio` (Remotion pipeline + LEARNINGS), `motion-broll` (cursor-driven
morphing B-roll for talking heads).

## 3. Tool selection (open-source first)
The user's §0d tool menu answer OVERRIDES these defaults (a tool marked "don't use" is never used).
Basics learned 2026-12-14 (read before planning): `references/basics-motion-design.md` (motion + sound + render QA, all
native), `references/basics-ugc-realism.md` (talking-video realism numbers), `references/playbook-self-install.md`.
Defaults (details + commands: `references/tools-opensource.md`; paid APIs: `references/tools-ai-apis.md`):
- `references/tools-craft-suite.md` — FilmCraft / LightCraft / PhotoCraft (headless CLI + MCP: grading, ducking, captions, covers, PSD templates) and ArtCraft 3D-blocking → image-to-video technique.
- **Compose**: HyperFrames (HTML+GSAP, Apache-2.0, `npx hyperframes`) → Remotion if a Remotion
  project already exists / user is licensed. Math: Manim.
- **Cut/encode/mix**: ffmpeg via `scripts/` (cut.py, mix.py, export.py).
- **Transcribe**: faster-whisper (`scripts/transcribe.py`); whisperX for tighter karaoke.
- **Silence/filler cuts**: `scripts/autocut.py` (from word timings) or auto-editor binary.
- **Reframe 9:16**: `scripts/reframe.py` (face-centred crop; static or smoothed).
- **Captions**: code-rendered in the composition, or `scripts/captions_ass.py` → ffmpeg burn (fastest).
- **Voice (default since 2026-10-27)**: user recording > **Gemini TTS "Leda"** (`scripts/gemini_tts.py`, expressive
  American female; whole script in ONE request with per-paragraph director's notes — see
  `templates/examples/gemini-expressive-profile.txt`; free tier ≈ 10 req/day on 3.8-flash-tts, 2.5-flash-preview-tts as
  fallback; word times from faster-whisper) > ElevenLabs clone (if key; `sk_…`, use the user's own voice by name,
  spell acronyms "G A 4", speed 1.05–1.2, v3 tags like `[shouting]` for screams) > OpenAI TTS >
  Kokoro (Apache, local).
- **Music**: user-licensed > ElevenLabs Music (exact length) > YouTube Audio Library/Pixabay/Mixkit
  > ACE-Step (MIT). Bar-align cuts; land the drop on the payoff.
- **Generated video/images** (only on access, after the user OKs the cost): Higgsfield/fal/Replicate
  aggregators, Seedance/Kling/Muse/Veo/Runway (**Sora API shut down 2026-09-24: never route to it**); free: Wan 2.2 (GPU).
  Current pick-a-tool table + 12 GB local list: `references/tools-ai-2026-update.md` (wins over the Oct tool files).
  Prefer real footage — it reads human.

## 3a. GPU gate — detect hardware FIRST, every project (user rule, 2026-10-09)
Run once at the start: `nvidia-smi --query-gpu=name,memory.total --format=csv` (NVIDIA), else
`powershell "Get-CimInstance Win32_VideoController | Select Name,AdapterRAM"` (Windows) / `system_profiler SPDisplaysDataType` (macOS).
- **Discrete GPU found (NVIDIA ≥ 6 GB, or Apple Silicon)** → use GPU-dependent tools freely: FilmCraft/LightCraft/PhotoCraft
  (wgpu, build or install; FilmCraft NVENC H.264/HEVC export `hardwareEncoding`), ffmpeg `-c:v h264_nvenc/hevc_nvenc`,
  RVM/BiRefNet/rembg matting on CUDA, local generators (Wan 2.2, ACE-Step, Kokoro), whisper on CUDA (`--device cuda`),
  Three.js/WebGL renders at full concurrency. Record the GPU in project state.
- **No discrete GPU (integrated only / unknown)** → do NOT silently start GPU-heavy tools. ASK the user first
  (AskUserQuestion): run it slowly on CPU, use a cloud/paid API instead, or skip that step. Defaults that stay fine on CPU:
  ffmpeg libx264, faster-whisper int8 on CPU, Remotion/HyperFrames, rvm_fast at reduced res.
- Never assume the machine from a previous session — sessions move between devices.

## 4. The fast pipeline (preview ladder — each step ~10× cheaper than the next)
1. **Ingest once**: conform footage to CFR 30, short GOP (`-g 15`), AAC 48 k; cache by ID.
   Phone HDR (HLG): plain scale + slight eq usually beats tonemapping.
2. **Text first**: `transcribe.py` → `transcript.txt` (+ `--fix "link UTM=linkutm,GFO=GA4"`).
   Plan from text, not frames. Look at frames only at decision points (contact sheets).
3. **Script/beat sheet** (C1, show the user): scenes/clips, spoken lines, on-screen text, timing
   anchored to WORDS. For clips: ranked list with timestamps + hook line + why.
4. **Edit list**: `autocut.py` (pauses >0.35 s → 0.18 s, fillers out, 0.06/0.08 s pads) or a
   hand-picked keep list; extend the last segment to the full sentence end. `cut.py --voice
   --clean --video` renders voice + any face/screen track from the SAME list (lip-sync exact;
   `--zones/--freeze` when an on-screen cam moves).
5. **Hook audio** if needed: 2–3 TTS takes → previews that continue into the real footage → user
   picks. Blend: highpass 110 / lowpass 8.5k / −2 dB@3 kHz / tiny room / match level.
6. **Compose** from templates (`templates/`) + `brand.json`; never hand-build a scene the registry
   already has (`npx hyperframes add …`). Determinism: no clock/random/fetch mid-render.
7. **Stills** (C2): 6–10 hero frames, one contact sheet, with `qa.py --safe` overlay. Fix here —
   ~80% of feedback lands at this stage.
8. **No draft render** (user rule 2026-12-09, §8a): prove motion/timing on stills + an 18-frame review sheet; render a
   draft only if the user asks.
9. **Final silent render** at the agreed resolution (§8a: personal 9:16 reels 1440×2560@60, product promos 4K60).
   Avoid backdrop-filter/static blur/large shadows on many layers (bake them as images). Directional motion blur on fast
   moves is still REQUIRED (§0m.4; the kit's `motionBlur()` is cheap: one SVG filter on the moving layer only).
10. **Mix**: `mix.py --voice … --music … --lufs -14` (ducked, two-pass loudnorm, bounded; music-only → −10, §8a).
11. **Export + QA**: `export.py … --platforms reels,shorts,linkedin` (runs qa.py). Deliver C4 with
    the gate report, SRT and the cover (§8a). Then ASK which copy they want (IG caption / YouTube
    description / X / LinkedIn) and research + write only those (§6).

**Re-render minimally**: classify feedback — audio-only → remux; one scene → render that frame
range + splice; brand token → stills first; timing/VO → re-resolve anchors. Batch all feedback
into one pass. Vague feedback ("not good") → ask WHAT (opening/middle/text/audio) before rebuilding.

## 5. Craft numbers (cheat sheet — full rationale in `references/craft-shortform.md`)
| | |
|---|---|
| Speech starts | frame 1; hook 5–12 spoken words + 3–7 on-screen words |
| Visual change | every 2–5 s; beat every 5–7 s; verbal re-hook every 10–15 s |
| Silence cut | >0.3–0.5 s; pad 2–4 f pre / 3–6 f post; keep a pause before the punchline |
| Punch-in | 110–120% routine, 130–150% emphasis (hide jump cuts) — **never on the user's own footage/face/demos (§8a)** |
| B-roll | every 4–8 s, 1.5–4 s each, literal to the words |
| Captions | 2–5 words/chunk, ≤2 lines ≤32 chars, baseline ~1150–1350 px, bold, proofread |
| Loudness | −14 LUFS integrated, true peak ≤ −1 dBTP; music ~19 dB under voice; music-only ≈ −10 LUFS (§8a) |
| SFX | 3–8 per 30 s, 6–12 dB under voice; 0.3–1 s music dropout before the key line |
| Payoff | quick win in first 10 s; best payoff ~⅔ in; end hard on payoff or loop |
| CTA | spoken in the last 2–4 s (+ on screen, moving). No static outro card; launch teasers/ads: animated lockup ≤ 2.5 s (§8a) |
| Lengths | Reels 30–90 s; TikTok 15–45 s (>60 s for Creator Rewards); Shorts ≤60 s if any 3rd-party music; LinkedIn ≤2 min (aim 20–45 s); X ≤140 s free |

## 6. Delivery packaging (`references/platforms.md`)
- One clean master → per-platform exports (`export.py`). Never re-upload another platform's watermark.
- Instagram: ≤5 hashtags, links not clickable in captions (link in bio / comment-keyword CTA),
  grid crops to 3:4 → cover title inside the centre 1080×1080. YouTube Shorts: links not
  clickable; use "Related video". LinkedIn/X: link in the first comment/reply. SRT for YT/LinkedIn/X/FB.
- Disclose realistic AI voice/likeness via platform toggles.
- **ASK FIRST, then research, then write (user rule 2026-12-16).** Never auto-write captions/descriptions.
  After the video (or any content) is delivered, ask ONE question: which copy do they want? Options, multi-select:
  **Instagram caption · YouTube title + description · X (Twitter) post · LinkedIn post** (or none). Write only what
  they pick. Before writing, **research for that exact content**: verify every fact/number in the video, look up
  what people actually search for the topic on each picked platform (search terms, current hashtags, how top
  posts on that topic open), and check the platform's current rules (`references/platforms.md`). Then draft per
  platform in its own native shape (IG = Job A caption via `ig-caption`; YouTube = title + description + #shorts
  via `caption-writer-sms`; X = short punchy post/thread via `post-writer-sms`/`thread-writer-sms`; LinkedIn =
  long-form story post via `post-writer-sms`), run `ig-human` on all of it, and deliver in the user's format
  (body + [keywords] + hashtags, plain ASCII) as one .txt per platform in the reel's Desktop folder.
  **Why:** copy written by default was often unused; every piece must be researched for the content.
- Copy around the video (5–7 labelled hook variants, caption hook→payoff→CTA, carousel cut-down,
  Part 1–N series, repurposing plan, post-mortem analytics): `references/social-copy-playbook.md`
  (from the BlackTwist social-media-skills pack in the repo's `social-media-skills/`).

## 7. Keep learning
After every delivery or feedback round, append the lesson to `references/production-lessons.md`
(and the user's memory). The repo is the MASTER copy: `E:\video studio and claude work\claude-video-studio\`
(renamed from `ai-editing-tool` on 2026-11-26; GitHub `krish9937/claude-video-studio`, and the old URL redirects)
(since 2026-10-22). Edit lessons there, then run `E:\video studio and claude work\sync-skills.ps1` to copy
them into `~/.claude/skills/`, then commit + **push** (user rule 2026-11-25; an unpushed lesson never reaches the other
machine). If the lesson changes a standing rule, update its §8a row too. Don't wait to be asked.
Any agent (not only Claude) can also drop a lesson file in `knowledge/lessons/inbox/` and run `tools/merge_lessons.py`;
`tools/sync-skills.ps1` installs into `~/.claude/skills` AND `~/.agents/skills`; `tools/lint_skills.py` gates commits.
Full self-update protocol (freshness tags, research refresh, weekly agent PR): `/AGENTS.md` §4.

### Delivery hygiene + default polish (user rule, 2026)
- Deliver into ONE Desktop folder: `Desktop\Reels\<Reel-name>\` (mp4 + cover jpg; copy .txt only for the platforms the user picked when asked, §6), one subfolder per reel (user 2026-12-10), replaced in place on revisions. Work files go to `E:\video studio and claude work\work\<project>\` (was `D:\codes\work` on the old laptop) — never Desktop folders, never extra docs unless asked.
- On any user footage, by default: enhance + boost the voice (EQ presence, compression, de-ess, pre-level to −16 LUFS, master −14 LUFS / ≤ −1 dBTP — §8a), denoise/sharpen the picture, render high quality (`--jpeg-quality=100 --crf=12`).
- Motion defaults: fast entrances (0.12–0.3 s), punch-ins on key words (not on the user's own footage — §8a); check every number/label stays inside its card (no edge clipping).

## 8. The user's standing preferences (mirrors Claude's memory — kept here so they travel to every device)
- Intake: ask everything once; ALWAYS ask orientation + subtitle style (never reuse the last one); propose 2–3 themes and get
  approval before ANY generation; act like a pro editor (options + notes, no surprise renders).
- Hooks: spoken + catchy in the first second (no logo/music/text-only openings for VO videos); first 2 s decide retention —
  fast, bright, bassy; slow-mo only on key moments; never repeat a screen.
- Launch / hype reels: bass-heavy music (bass house, hard drop) + explosion FX on hits + ≥ 2 real-3D set pieces + real product
  UI driving a live phone preview. Calm "clean motion" was judged "lame".
- Readability: any text / feature explanation stays ≥ 2.5 s (slow only those windows; keep other motion at speed).
- **Motion: §0m Motion law on every video.** Named motion spec in every plan, stills/review sheet before the full render (no rendered tests), motion_qa.py gate.
  "Animate everything" (10-23): every scene gets a camera move/parallax + physics entrance + secondary motion + object-driven transition.
- Scripts: value-first for non-technical viewers (time / money / growth; no UTM/GA4 jargon); brand promos speak in first person ("we").
- Look: crafted, not AI-ish; recreate UI as original illustration/rebuilt components, never pasted screenshots; B2B = no cartoons.
- Own-footage reels: fresh style each time, graphics behind the speaker (depth sandwich, RVM matte), sharp (no upscaling,
  100 % crop QA), neutral/cool white balance (never yellow), no stylised grade unless asked, very low music under the voice.
- Covers / thumbnails, voice, loudness, end cards, zoom, full-screen cap, Hindi captions, resolution: **§8a**.
- Delivery: `Desktop\Reels\<Reel-name>\` = final mp4 + cover + packaging .txt only (2026-12-10); all work files in `E:\video studio and claude work\work\<project>`; QA (decode, loudness per §8a) before delivering.
- Combine all skills (old + new) on every video; lesson logging + pull/push routine = §0.1 / §7 / §8a "Repo".
- Hardware: run the §3a GPU gate first — GPU tools only with a GPU, otherwise ask.
- Higgsfield: ask yes/no for every video; every plan carries a credits/cost block (per tool, per job, total estimate).
- Tools (2026-12-14): before creating anything, ALWAYS ask what to use and what NOT to use (§0d tool menu: code only /
  free local AI / paid AI / real inputs / AI people). Never assume, never carry over, never swap silently.

## 8a. CURRENT RULES — single source of truth (de-duplicated 2026-12-10)
Lessons were logged many times over months, and older lines in `production-lessons.md`, other references, reel-maker and
video-studio still contradict each other. **Where anything conflicts with this table, this table wins.** When a new user rule
changes one of these, edit THIS row (with the date) — don't only append a new lesson.

| Topic | Current rule (date of the deciding feedback) |
|---|---|
| Visuals | **§0v (2026-12-15): 2–3 real style frames, picked by the user, before any build.** Code-only flat CSS is the last resort (rejected across ~15 reels). Real/AI pixels carry the world; code = captions/UI. A QA PASS ≠ good. |
| Drafts / tests | **No rendered drafts, previews or motion tests** unless the user asks (2026-12-09). Check motion on stills, contact sheets and an 18-frame review sheet, then render the full-quality final once. `qa.py` + `motion_qa.py` still gate the final. |
| Covers | **No fixed cover type** (user 2026-12-10: "dont be stuck in one loop… if you think a particular type will be best, go with that"). Each reel: pick the archetype that best sells THIS story — user's cut-out from a reel frame + story props, one hero object close-up, chart cliff, real reel frame + marker circle, big number, artifact (receipt/document) — and never repeat the previous reel's type. Faces are allowed (old no-face rule retired 2026-12-09). Decide yourself, don't ask. ~2–5 words, inside y 300–1600, no real brand logos (use generic marks). **9:16 cover only**; YouTube 1280×720 only if asked. **New design every reel** (no series template). Checklist: `production-lessons.md` thumbnail section. |
| Voice | **Ask which voice/provider** (the user may hand over a key: Cartesia sonic-3 via `scripts/cartesia_tts.py`, no speed param, Whisper-check 2-4 takes, 2026-12-14). User's own recording > **Gemini TTS "Leda"** (default since 2026-10-27; whisper-check every take, it can add lines) > ElevenLabs. ElevenLabs model = `eleven_v3` with audio tags, **except Indian-accent voices → `eleven_multilingual_v2`** (2026-11-28). "Smit" is the clone of Smit (linkutm co-founder), NOT the user's voice; use it only for linkutm founder content. **Expressive / story / multi-character VO → run the voice-casting process** (`references/voice-casting.md`, user: "really liked the narration… better than last time", 2026-12-10): one voice per role, auditioned on the REAL lines, v3 stability 0 + per-sentence emotion tags, numeric pre-check, user picks by ear. |
| Loudness | VO-led video (own footage or TTS): master **−14 LUFS, true peak ≤ −1 dBTP**. User-recorded voice: pre-level to **−16 LUFS** before mixing, boost it (EQ presence, compression, de-ess). Music bed **~19 dB under the voice** ("very low"). **Music-only promos ≈ −10 LUFS**, −1 dBTP (AAC limiter recipe in `production-lessons.md`). |
| End / outro | **No static logo / URL outro cards.** End hard on the payoff; CTA spoken in the last 2–4 s, on screen and moving. Exception: launch teasers and paid ads may end on an **animated** lockup ≤ 2.5 s. |
| Zoom | **No zoom, punch-in, scale or shake on the user's own footage, face or screen demos** (2026-12-04). Gym edits: ≤ 1.35× top-anchored, never crop the face. Punch-ins in §5 apply to other footage only. |
| Full-screen visuals | Own-footage reels: code/app/tweet/page visuals go **full-screen**, **~3 hero moments max**; the rest = the user in their **real room** with graphics around/behind the head (no replaced backgrounds) (2026-12-08). Product promos/demos: UI full-screen (§0.4). |
| Grade | Neutral or cool white balance, **never yellow/warm**; iPhone HLG → libplacebo (`production-lessons.md` 2026-10-27). No stylised grade unless asked. |
| Hindi / Hinglish | **Keep every Hindi line**; caption it in **Roman script**, as spoken; never force-translate (2026-10-26 — supersedes "no subs on Hindi lines"). |
| Resolution | Ask. Current practice: personal 9:16 reels **1440×2560 @60**; product promos **4K60**; 1080×1920@30 only when asked or for fast turnarounds. Never upscale the user's footage; sharpen the final; check 100 % crops. |
| Motion | §0m Motion law; the 2026-09 calm-motion rules are retired everywhere (incl. video-studio's craft bar). Launch/hype: bass + explosion FX on hits. |
| Questions | Full intake once (AskUserQuestion); on revisions don't over-ask — pick a direction, say it in one line, build. |
| Tools | **Ask what to use and what NOT to use before creating anything, every project** (2026-12-14): §0d tool menu (code only / free local AI / paid AI / real inputs / AI people). Recommend + cost per line; record in `project.md`; never carry over, never swap silently. Basics: `basics-motion-design.md`, `basics-ugc-realism.md`, `playbook-self-install.md`. |
| Repo | Edit only this repo (never `~/.claude/skills`), run `sync-skills.ps1`, pull before every job, commit + push after every lesson. |
| Research vs owner | (2026-12-20) `references/now.md` + the `*-2026*.md` research files are the general "what works now" layer; where they disagree with a row in this table (zoom, captions, music level, AI people, resolution), **this table wins**. Refresh research per `/AGENTS.md` §4; never overwrite owner rules from research. |
| AI labels / originality | (2026-12-20, platform rules) Realistic AI people/voices/scenes → the delivery .txt reminds the user to turn ON the platform AI label (Meta won't show unlabelled realistic AI to non-followers since 2026-12-02). Never deliver reposts, other apps' watermarks or template-identical batches. |

## 9. Setting up on a new device
1. `git clone https://github.com/krish9937/claude-video-studio` → copy each skill folder (content-studio, reel-maker,
   shorts-from-long, video-studio, motion-broll, hyperframes…) into `~/.claude/skills/`.
2. Memory: Claude Code keeps memory in `~/.claude/projects/<launch-folder-encoded>/memory/` (e.g. launched from
   `C:\Windows\System32` → `C--Windows-System32`). Launch Claude once from the folder you will work in, then copy the old
   `memory/*.md` into the NEW folder's `memory/` (names must match the new launch folder, or memory won't load).
3. Project code + assets (Remotion studio, work folder — now `E:\video studio and claude work\`) copy separately; API keys (`.env`) by a private channel — never git.
4. Tools: ffmpeg, Node 20+, Python 3.12 (+ faster-whisper venv) — exact Windows/NVIDIA recipe, versions and the
   pins that avoid broken installs: `references/setup-windows-gpu.md`; on a GPU machine also the Craft suite
   (`references/tools-craft-suite.md`, source zips in the repo's `tools-sources/`).

