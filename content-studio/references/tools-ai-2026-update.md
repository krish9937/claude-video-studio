<!-- freshness: verified=2026-12-20 ttl=14 topic=ai-tools -->
# AI tools: Dec 2026 update (research pass 2026-12-20)

NEWER than tools-ai-apis.md / tools-opensource.md (2026-10-01): where they disagree, THIS file wins. Pick-a-tool table = section 8, 12 GB local list = section 9, rules = section 10. Prices/VRAM figures are partly from aggregators: re-check the live price and ASK before any paid generation (user rule). Big claims to re-verify on first use: Sora shut down, no Veo 4, Gemini TTS price doubling 2027-01-01.


Researched 2026-12-20 for a code-first video agent (ffmpeg, Python, HyperFrames/Remotion) running on Windows with an RTX 3060 12 GB. The agent calls paid APIs only when the user holds the key.

**Tags:** [official] = vendor page, docs or press release. [benchmark/review] = independent leaderboard, press or tester. [unverified] = aggregator, SEO or affiliate blog, or a single uncorroborated source.

**How sure is this?** The field changed fast in H2 2026, and many sources are third-party aggregators. Most of them disagree on prices. **Check the live price page or the Generate-button quote before spending anything.**

---

## 0. TL;DR: what changed since mid-2025

- **Sora is dead.** OpenAI closed the Sora app and site on 2026-04-26 and switched off the Sora 2 API on 2026-09-24. Remove Sora from every skill. Sources: https://framesurfer.com/blogs/sora-2-pricing, https://www.arcads.ai/blog/new-ai-video-models-this-month (2026-12-14) [unverified ×2, consistent].
- **Google has no "Veo 4" yet.** Veo 3.1 (Lite/Fast/Standard) is still sold, but Google's new video line is **Gemini Omni Flash**: 1.0 preview 2026-06-30, 1.1 on 2026-08-27, 1.2 on 2026-11-05. Flow retired Veo 3.1 Fast and Quality on 2026-12-05. Sources: https://www.nereo.io/blog/google-flow-model-changes-december-2026 (2026-11-10) [unverified], https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview [official].
- **December 2026 releases:**
  - Meta **Muse Video 2** (12-16), currently #1 on Artificial Analysis and Arena
  - **PixVerse V7** (12-15, 60 s beta)
  - **Kling 4.5 Preview** (12-14, 45 s)
  - **Seedance 2.6** (announced 12-16, API not yet open)
  - **Nano Banana 3** (12-08: layers, alpha, SVG, 8K)
  - **FLUX 3.1** and **Seedream 5.5** (Nov–Dec)
- **Open weights worth knowing:**
  - FLUX 3 Image Klein (5.6B, 2026-10-15)
  - Qwen-Image-2.1 (7B, 2026-09-20, research licence)
  - Ideogram 4.0 (9.3B, 2026-06-03)
  - LTX-2.3 (22B)
  - HunyuanVideo 1.5 (8.3B)
  - Wan 2.2 (still the last open Wan; Wan 2.5 through 3.0 are hosted only)
  - MiniMax H3 (open weights, but the licence excludes US/EU/UK/KR)
  - ACE-Step 1.5 (music, under 4 GB)
  - SAM 3 / 3.1
- **Audio:**
  - ElevenLabs **Eleven v4** (2026-09-28), Music v2.5, Dubbing v2.5 (12-15) and a new **Eleven Lipsync** (12-17)
  - Suno **v6** (2026-09-09); Udio downloads are still disabled
  - Gemini TTS is now **3.8 Flash / Flash-Lite TTS (preview)**
  - Cartesia **Sonic 3.6**
- **Agent tooling:** HyperFrames (HeyGen, Apache-2.0, April 2026) and Remotion Agent Skills (January 2026; **Remotion's hosted MCP is deprecated**). OpenMontage was #1 on GitHub Trending in June 2026. DaVinci Resolve 21.1 (2026-09-08) added AI-assistant integration that works with Claude Code and Codex.

---

## 1. Video generation

### 1.1 Leaderboards (snapshot 2026-12-19)

Source: https://www.sandbase.ai/blog/december-2026-video-model-leaderboard-2026/ [benchmark/review]. Live board: https://artificialanalysis.ai/video/leaderboard/text-to-video [benchmark/review].

| Board | Order |
|---|---|
| AA text-to-video (with audio) | Muse Video 2 1260 · PixVerse V7 1209 · HappyWan 1197 · Agnes Video 3.0 Preview 1174 · Utopai X 1171 · Wan 3.0 1169 · … Seedance 2.5 1151 (#9) · MAGI-2 1149 · Kling 4.0 1143 (#15) |
| AA image-to-video | HappyWan / PixVerse V7 / Muse Video 2 effectively tied at about 1185, then Seedance 2.5 1158, MAGI-2 1156 |
| Arena text-to-video (12-16) | Muse Video 2 1595 · Gemini Omni 1.2 Flash 1539 · Omni 1.1 Flash 1513 · Kling 4.0 1507 · Seedance 2.5 720p 1486 |

AA and Arena use different scales. A model missing from a board has not been judged worse. Veo 3.1 is not in the current top rows.

### 1.2 Model-by-model

| Model | Latest / date | Specs | Price | API | Strengths | Known failures / limits | Source |
|---|---|---|---|---|---|---|---|
| **Meta Muse Video 2** | 2026-12-16 | 4–30 s, **720p only**, native synced audio, generate/extend/edit | **$0.08/s** (Meta API `muse-video-2.0`); Higgsfield 1 cr/s promo until 12-22, then 2.75 | Meta Model API; also on fal, OpenRouter, Higgsfield, Runway | #1 on most boards; strong at editing | 720p ceiling, so upscale for 1080p/4K delivery; gradual rollout | https://www.testingcatalog.com/meta-releases-muse-image-2-and-muse-video-2-on-muse-and-apis/ [benchmark/review]; https://alphasignal.ai/news/meta-releases-muse-video-2-to-turn-reference-images-into-editable-sequences [unverified] |
| **Google Gemini Omni Flash 1.2** | 2026-11-05 | Up to 15 s, multi-turn editing, better reference adherence and multi-speaker lip-sync | Flow: 3 cr/s at 720p, 1 cr/s at 360p (50 free cr/day). API about $0.10/s at 720p, token-billed at $17.50/M output | Gemini API `gemini-omni-1.2-flash` (1.1 shut 2026-12-03) | #2 on Arena; best Google option | 15 s cap; token billing makes per-second cost an estimate | https://www.nereo.io/blog/google-flow-model-changes-december-2026 [unverified]; https://www.eesel.ai/blog/gemini-omni-flash-pricing [unverified] |
| **Google Veo 3.1 (Lite/Fast/Std)** | October 2025; Lite 2026-03-31 | 4/6/8 s, first/last frame, ingredients, native audio, 4K on Standard | API: Lite $0.05/s at 720p, $0.08/s at 1080p; Fast $0.10–0.12/s; Std $0.40/s, $0.60/s at 4K. Higgsfield 40 cr per 4 s | Gemini API / Vertex | Cinematic, atmospheric shots and dialogue | 8 s cap. Flow dropped Fast/Quality on 12-05. AI Studio has displayed the wrong price ($0.05 per video when billing is per second) | https://the-decoder.com/googles-veo-3-1-lite-cuts-video-generation-costs-by-more-than-half/ [benchmark/review]; https://deepmind.google/models/veo/ [official]; https://discuss.ai.google.dev/t/veo-3-1-lite-pricing-shows-0-05-per-video-but-actually-costs-8-times-more/143844 [unverified] |
| **OpenAI Sora 2 / 2 Pro** | **Discontinued** (app 2026-04-26, API 2026-09-24) | — | — | none | — | Do not use | https://framesurfer.com/blogs/sora-2-pricing [unverified] |
| **Kling 4.0 / 4.0 Flash** | 2026-10-16/17; Flash 2026-11-07 | 3–30 s; 720p/1080p/4K; stereo audio; up to 15 refs (10 images, 5 videos, voice, 7 Elements); up to 10 keyframes; 8k-token prompts. Flash: 20 s, 720p | Higgsfield: 12.5 cr per 5 s at 720p, 18.75 at 1080p, 45 at 4K | Kling API, fal | Stable motion, push-in/orbit camera moves, on-screen text stays stable, multi-character Elements | HDR and extend were "coming soon" at launch; reference-video input budget is 30 s total | https://www.globenewswire.com/news-release/2026/10/16/3382768/0/en/ [official]; https://fal.ai/learn/tools/what-is-kling-4-0 (2026-09-30) [benchmark/review] |
| **Kling 4.5 Preview** | 2026-12-14 | 1080p, 3–45 s single take, 480p draft mode, 18 new dialogue languages | Higgsfield 2 cr/s at 480p draft, 7.75 cr/s at 1080p (launch discount ends 12-21) | Web, MCP, enterprise API | Long takes; cheap drafts | Preview; trackers dispute how broadly it has rolled out | https://www.cined.com/kling-4-5-preview-released-45-second-generations-480p-draft-mode-18-new-dialogue-languages/ [benchmark/review] |
| **ByteDance Seedance 2.5 / 2.5 Flash** | 2.5: 2026-07-31; Flash: 2026-11-25 | 30 s native audio+video in one pass; multi-round extend; **50 refs** (30 images, 10 videos, 10 audio); timestamped segments; green-screen, camera-perspective and reference edits; 480p draft mode | Higgsfield 35 cr per 5 s at 720p, 15 cr at 480p draft, 80 cr per 5 s at 1080p | BytePlus ModelArk, fal, WaveSpeed, Higgsfield, CapCut/Dreamina | Realistic people, dialogue, multi-shot, ads, VFX | ByteDance itself says complex physical motion and multi-subject interaction are weak. Native resolution is disputed (720p, 1080p on some hosts). 24 fps native | https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5 [official]; https://aliteq.com/which-higgsfield-model-to-use (2026-12-20) [unverified] |
| **Seedance 2.6 / 2.6 Flash** | Announced 2026-12-16 | Native 4K; better editing, extension and reference handling | Higgsfield 80 cr per 10 s; Flash 30 cr per 10 s | Rolling out via CapCut first; **API not open yet** | — | Specs unpublished | https://technode.com/2026/12/16/bytedance-launches-seedance-2-6-with-improved-video-editing-and-extension/ [benchmark/review] |
| **PixVerse V7** | 2026-12-15 | Up to 60 s (beta), 2K, native audio, up to 40 shots, 0.1 s timestamp prompts | API about $8.45/min (disputed) | PixVerse API | Longest single pass; #2 on AA text-to-video | 60 s mode is beta with higher variance; not in Arena top 15 | https://pixverse.ai/en/blog/pixverse-unveils-v7 [official] |
| **Runway Gen-4.5 / Aleph 2.0** | Gen-4.5 Dec 2025; Aleph 2.0 2026-05-21 | Gen-4.5: 720p, 10 s. Aleph 2.0: multi-scene **video-to-video edits** up to 30 s at 1080p, consistent across shots | Credit plans | Runway API; enterprise via Baseten | Editing existing footage (relight, restyle, add/remove) | No Gen-5; Gen-4.5 generation is behind the leaders | https://alphasignal.ai/news/runway-brings-gen-4-5-and-aleph-2-0-to-private-enterprise-deployments (2026-10-14) [unverified]; https://videogenreview.com/change-notes/runway-release-notes/ [unverified] |
| **Luma Ray 3.2** | 2026-06-09 | 5/10 s, 1080p, keyframes across the whole clip, **Reframe** (9:16 ↔ 16:9 ↔ 21:9) | About $0.10/s at 540p, $0.20/s at 720p, $0.40/s at 1080p (Hedra listing) | Luma API (first Ray with an API), Replicate, ComfyUI | Keyframe control; reframing existing footage | No native audio | https://lumalabs.ai/ray3-2 [official]; https://itbrief.news/story/luma-launches-ray3-2-with-tighter-ai-video-control [benchmark/review] |
| **MiniMax H3 (Hailuo 3)** | 2026-07-31 | 15 s, 2K, stereo audio; text/image/video/audio inputs | Cheap (MiniMax API `MiniMax-H3`); Hailuo 2.3 Fast is 4 cr per 6 s on Higgsfield | MiniMax API, Vercel | Price, dynamic motion | Open weights exist, but the **licence excludes US/EU/UK/KR**; no VRAM figure published | https://platform.minimax.io/docs/release-notes [official]; https://www.eweek.com/news/minimax-h3-2k-ai-video-open-weights/ [benchmark/review] |
| **Wan 3.0 / 3.0 Prime / HappyWan** | Beta 2026-08-06, GA about 08-24; HappyWan early Dec | Reference-driven 30 s clips; exact first/last frame | Higgsfield 7.5 cr per 5 s (cheapest premium-tier option) | Alibaba Model Studio `wan3.0-video`, third-party hosts | Cheap; first/last-frame control; HappyWan is a top image-to-video and editing model | **No open weights** (as of 2026-11-05) | https://kenerateai.com/blogs/is-wan-3-0-open-source [unverified]; https://videogenapi.com/blog/wan-3-0-release [unverified] |
| **MAGI-2** | Late Nov / early Dec 2026 | 30 s continuous take with dialogue, 1080p | $0.08/s; Higgsfield 2.5 cr/s | Hosted | 1080p at Muse's price | Mid-pack on boards | sandbase (above) [benchmark/review] |
| **Pika 2.5** | January 2026 | Pikaffects, Pikaformance lip-sync | Subscription | Limited | Meme effects | Outside the top 10 since mid-2026; minor player | https://awesomeagents.ai/models/pika-2-5/ [unverified] |
| **Midjourney Video V1** | June 2025 (V8.x images in 2026) | 5 s clips, extendable to 21 s | Midjourney subscription | **No public API** | Aesthetic animation of Midjourney stills | Claimed 10 s/60 fps V8.1 video mode is unverified | https://techcrunch.com/2025/06/18/midjourney-launches-its-first-ai-video-generation-model-V1 [benchmark/review] |
| **Grok Imagine Video 1.5** | 2026 | Audio-synced video | Higgsfield 22.5 cr per 5 s | xAI | Higgsfield's pick for synced audio | Little independent data | aliteq (above) [unverified] |

### 1.3 Higgsfield (aggregator) as of December 2026

Sources: https://aliteq.com/which-higgsfield-model-to-use (2026-12-20) [unverified]; https://www.imagine.art/insights/higgsfield-ai-pricing [unverified].

- **Plans:** Starter $19 for 270 cr · Plus $59 for 1,200 cr · Ultra $129 for 3,000 cr.
- **Video models:** Seedance 2.5/2.6/2.0, Kling 4.5/4.0/3.0, Veo 3.1 (and Fast), Wan 3.0, Hailuo 2.3, Grok Imagine 1.5, MAGI-2, Muse Video 2.
- **Image models:** Soul 2.0 (0.12 cr), Nano Banana 2/3, GPT Image (about 1 cr), Seedream, Recraft, FLUX.
- **Tools:** DoP (camera/VFX), Speak 2.0 / Lipsync Studio (about 14 cr per 5 s), Marketing Studio (60 cr per 12 s), Anime Studio, Popcorn storyboards, Upscale.
- **Higgsfield's own picks:** realism → Seedance; stylised or multi-shot → Kling; exact first/last frame → Wan 3.0; consistent face → Soul ID.
- **Cheap-draft pattern:** Kling 3.0 Turbo (7.5 cr) or Seedance 480p draft (15 cr) before the full render. The user's memory says to show the prompt and cost and ask before any spend.

### 1.4 Open-source video that runs on 12 GB (RTX 3060)

| Model | Licence | 12 GB reality | Source |
|---|---|---|---|
| **Wan 2.2 TI2V-5B** | Apache-2.0 | Runs in about 8 GB with ComfyUI offload; 720p at 24 fps; a 5 s clip takes under 9 min on a consumer GPU (Alibaba figure) | https://aliteq.com/best-open-source-ai-video-generator (2026-12-20) [unverified] |
| **Wan 2.2 A14B (GGUF Q4_K_M + 4-step LoRA)** | Apache-2.0 | Most-reported route on 3060 12 GB: about 5 min per clip at 720p/41 frames, high/low-noise halves offloaded in turn. First run is slow from a hard drive | https://www.wan27.org/blog/wan-2-2-gguf-guide [unverified]; https://insiderllm.com/pdfs/local-ai-video-rtx-3060-vs-3090.pdf [unverified] |
| **LTX-2 / 2.3 / 2.5 (GGUF Q4_K_S)** | LTX community / Apache (disputed) | Tight: Q4 at about 10–11 GB. About 4.7 min for a 4 s 1536×1024 clip **with audio** on a 3060. Needs current ComfyUI-GGUF; resolution must be a multiple of 32 | https://huggingface.co/QuantStack/LTX-2-GGUF [official-ish]; https://www.nvidia.com/en-gb/geforce/news/rtx-ai-video-generation-guide [official]; https://llmapi.ai/models/lightricks-ltx-2-3/ [unverified] |
| **HunyuanVideo 1.5 (8.3B)** | Tencent licence | Wan2GP claims about 6 GB with offload plus an 8-step LoRA. GGUF Q4 is fine; Q3 and below loses quality | https://huggingface.co/tencent/HunyuanVideo-1.5 [official] |
| **Not feasible on 12 GB:** Wan 2.2 14B fp16, LTX-2.3 bf16 (32–44 GB), MiniMax H3 (licence also bars US/EU/UK), InfiniteTalk at 720p | — | — | — |

**Verdict for the agent:** local generation is fine for b-roll, textures and loops at 3–5 minutes per 4–5 s clip. Hero shots should go to a paid API.

---

## 2. Image generation and editing

| Model | Date | Highlights | Price / API | Weaknesses | Source |
|---|---|---|---|---|---|
| **Nano Banana 3** (Google) | 2026-12-08 | Splits images into layers and fills hidden areas; **native transparent alpha**; object-level edits; exact HEX colours and named fonts; **editable SVG export**; upscale to 8K; SynthID + C2PA | `gemini-nano-banana-3`, paid tier only. Per image: 1K $0.0336 · 2K $0.0504 · 4K $0.113 · 8K $0.34 (Batch half price) | Blurry or garbled small text at 1K; imperfect character consistency; occasional left/right confusion; "persistent subject pose"; behind GPT Image on colour and fonts | https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/ [official]; https://venturebeat.com/technology/googles-nano-banana-3-is-here-and-now-lets-you-spot-edit-ai-images-upscale-to-8k-and-export-svgs-via-api [benchmark/review] |
| **GPT Image 2.6** (Sunburst / Flare) | 2026-11-04 | About 50% faster than 2.5; best text rendering and colour/font control; GIF and SVG output | $30/M image-output tokens, $8/M image input, $5/M text input; **no Batch** | Low-quality tier now costs about 4.2× what 2.5 did | https://developers.openai.com/api/docs/pricing [official]; https://fourweekmba.com/ai-openai-says-images-2-6-is-50-faster-at-the-same-30-rate/ [unverified] |
| **FLUX 3 family** (BFL) | FLUX 3 Image (hosted); **Klein open 2026-10-15**; FLUX 3.1 2026-12-03; FLUX 3 Max keyframes for video 2026-11-30 | Klein: 5.6B, up to 10 reference images, native 4K, bounding-box edits. BF16 is 11.2 GB, FP8 5.6 GB, INT8 build runs on 8 GB | BFL API; Klein weights under FLUX Kommunity licence (free commercial use for smaller businesses) | Flagship weights closed; FLUX 3 Dev not released | https://bfl.ai/blog/flux-3-image-klein [official]; https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses [benchmark/review] |
| FLUX.1 Kontext | 2025-05-29 | In-context editing (predecessor) | Dev weights non-commercial | Superseded by FLUX 3 Klein editing | https://en.wikipedia.org/wiki/Flux_(text-to-image_model) [benchmark/review] |
| **Seedream 5.5** (ByteDance) | 2026-11-09 | Up to 100 edit rounds without drifting; native RGBA; better text | Dreamina, CapCut, BytePlus; Higgsfield about 1 cr | Benchmarks are self-reported; Pro version not out | https://letsdatascience.com/news/bytedance-seed-launches-seedream-55-with-100-round-stable-ed-92d2e6e8 [benchmark/review] |
| **Muse Image 2** (Meta) | 2026-12-16 | Pairs with Muse Video 2 | $0.01/image | New | https://www.testingcatalog.com/meta-releases-muse-image-2-and-muse-video-2-on-muse-and-apis/ [benchmark/review] |
| **Midjourney V8.x** | V8 alpha 2026-03-17 → V8.1 04-30 → V8.2 07-24 | Aesthetic and stylised images | Subscription, **no official API** | Unusable from code | https://www.itechguides.com/midjourney-8-incoming-v8-2-has-arrived-with-faster-performance-and-a-new-model-generation/ [unverified] |
| **Ideogram 4.0** | 2026-06-03 | **Open weights**, 9.3B DiT, native 2K, best open-weight text rendering | About $0.06/image hosted | Alpha and editable text layers promised for a later release | https://ideogram.ai/news/ideogram-4.0/ [official]; https://the-decoder.com/ideogram-4-0-drops-as-an-open-weight-model-with-native-2k-resolution-and-improved-text-rendering/ [benchmark/review] |
| **Qwen-Image-2.1** | 2026-09-20 | 7B open weights; native transparency; 10-image editing | HF/ModelScope; **research licence, commercial use needs a paid licence (disputed)** | bf16 peaks around 34 GB; use FP8/GGUF | https://raw.githubusercontent.com/QwenLM/Qwen-Image-2.1/main/README.md [official]; https://www.tomshardware.com/tech-industry/artificial-intelligence/alibaba-claims-new-qwen-image-2-1-ai-model-beats-google-nano-banana-2-0-with-minuscule-7b-parameter-model-benchmarks-show-open-weight-contender-is-competitive-with-openai-and-meta-image-models [benchmark/review] |
| **Z-Image-Turbo** (Alibaba) | Late 2025 | 6B, Apache-2.0, photoreal, good in-image text | Local | — | https://decrypt.co/350572/chinas-z-image-dethrones-flux-king-of-ai-art [benchmark/review] |

**Open-source image models on 12 GB:** FLUX 3 Klein (INT8/FP8), FLUX.2 [klein] 4B (Apache-2.0, January 2026), Z-Image-Turbo (GGUF), Qwen-Image-2.1 (FP8 or GGUF Q4–Q5, non-commercial caution), Ideogram 4.0 (quantized; VRAM unverified). Source: https://modelfit.io/image/best-model-12gb-vram/ [unverified].

---

## 3. Lip-sync, avatars and talking heads

| Tool | Latest | Notes / price | Source |
|---|---|---|---|
| **HeyGen Avatar V** | November 2026 | Digital twin up to 1080p. API about **$7.20/min ($0.12/s)**, prepaid pay-as-you-go with no free API credits. Twin creation $2.13, photo avatar $1.32. HeyGen also maintains HyperFrames and a hosted MCP | https://aimlapi.com/models/heygen-avatar-v [unverified]; https://ugcgen.ai/heygen-api-pricing [unverified] |
| **Synthesia Express-3** | July 2026 | Better lip-sync, body and gestures; about 2× faster; included on all plans. Corporate training look | https://theresanaiforthat.com/model/express-3/ [unverified] |
| **Mirage (formerly Captions)** | Mirage Avatar X | Audio-to-video foundation model for UGC-style actors; Mirage API; Mirage Edit | https://captions.ai/help/docs/project/mirage [official] |
| **Hedra** | Character-3 (March 2025), Omnia (February 2026), **Avatar** (up to 10 min, 540p–1080p) | Also resells OmniHuman 1.5, HeyGen and Luma | https://www.hedra.com/video-models/hedra-avatar [official] |
| **OmniHuman 2.0** (ByteDance/BytePlus) | 2026-10-15 | One image plus up to **300 s** of audio; 720p native; prompt controls gestures and camera; about $0.07/s. Version 1.5 still offers 1080p and seed control | https://www.eachlabs.ai/blog/omnihuman-2-0-five-minutes-from-one-photo [unverified]; https://www.all-ai.de/news/news26/omnihuman-2-ki-avatare-start [benchmark/review] |
| **ElevenLabs Eleven Lipsync** | 2026-12-17 | Re-lips existing video to a new audio track; first ElevenLabs lip-sync model. Details thin | https://www.polskamaxxing.pl/news/2026-12-17-elevenlabs-lipsync [unverified] |
| **Higgsfield Speak 2.0 / Lipsync Studio** | 2026 | About 14 cr per 5 s | aliteq [unverified] |
| **Kling 4.0, Seedance 2.5, Omni Flash 1.2, Muse Video 2** | — | Native dialogue lip-sync inside generation. Often better than a separate lip-sync pass for AI-generated actors | see section 1 |
| VidLab | — | No reliable 2026 data found | [unverified] |

**Open-source lip-sync:**

- **LatentSync 1.6** (ByteDance, 512 px): the best quality for re-lipping existing video. Needs **18 GB+**, so it does **not fit 12 GB** without heavy tricks. Reported blur.
- **MuseTalk** (Tencent, MIT): real-time, about 4 GB, commercially usable. Mouth jitter and weaker identity preservation. **This is the 12 GB pick.**
- **InfiniteTalk** (Apache-2.0, Wan 2.1 14B): full talking video with body motion. Too heavy for 720p on 12 GB.
- **KeySync, LTX LipDub (IC-LoRA on LTX-2.3, gated):** watchlist.
- **Wav2Lip:** sync is accurate but the output is blurry, and the licence is non-commercial.
- **Hallo2 / EchoMimic:** portrait animation from a still image, not dubbing.

Sources: https://instavar.com/research/ai-video/open-source-lip-sync-models (2026-05-22) [benchmark/review]; https://sync.so/blog/the-best-free-open-source-lipsync-tools-2 [unverified].

---

## 4. Voice, music and SFX

| Tool | Latest | Price / API | Notes | Source |
|---|---|---|---|---|
| **ElevenLabs Eleven v4** | 2026-09-28 | $0.08 per 1K characters; v4 Turbo $0.04 per 1K | 90+ languages; richer audio tags; "most emotive". 10K characters per request; tags and spaces are billed. **For Indian voices, A/B test v4 against multilingual_v2 by ear** (the user's notes say v3 was worse than v2 for Indian voices) | https://elevenlabs.io/blog/eleven-v4 [official]; https://elevenlabs.io/pricing/api [official]; https://techcrunch.com/2026/09/28/elevenlabs-new-v4-speech-model-supports-more-expression-control-and-90-languages/ [benchmark/review] |
| ElevenLabs Music v2.5 | Late 2026 | Credits | Default in ElevenMusic; **music_v1 is removed on 2027-01-31** | https://elevenlabs.io/blog/music-v2-5-model [official] |
| ElevenLabs SFX v2 (`eleven_text_to_sound_v2`) | 2025–26 | About $0.12/min listed; fal $0.002/s | Max length 22–30 s (sources disagree) | https://elevenlabs.io/docs/help-center/product/content-production/sound-effects [official] |
| ElevenLabs Dubbing v2.5 | 2026-12-15 | — | Translates sung vocals as well, 90+ languages | https://theinference.org/article/elevenlabs-ships-a-dubbing-model-that-sings-in-the-performer-s-voice-across-90-plus-languages [benchmark/review] |
| **Gemini TTS** | 3.1 Flash TTS (2026-04-15); **3.8 Flash / Flash-Lite TTS preview** | 3.8 Flash: $0.50/M input, $9/M audio output **until 2026-12-31, then $1 / $18**. Flash-Lite $6/M output, then $12 | Same prebuilt voices (Leda etc.); 70–100+ languages. Prices **double on 2027-01-01**. Strip the C2PA tail as before | https://cloud.google.com/text-to-speech/pricing [official]; https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-tts [official] |
| OpenAI TTS | `gpt-4o-mini-tts-2025-12-15` | — | Reportedly shuts down 2027-01-06; replacement is GPT-Realtime 2.1 Mini [unverified]. Dec-2025 snapshot criticised for ignoring instructions | https://developers.openai.com/api/docs/models/gpt-4o-mini-tts [official]; https://www.gradually.ai/en/ai-models/gpt-4o-mini-tts/ [unverified] |
| Cartesia | **Sonic 3.6** GA | Per character | Lowest latency, 44 languages. The user removed the key, so skip | https://docs.cartesia.ai/build-with-cartesia/tts-models/latest [official] |
| **Suno v6** (v6 / v6-wild / v6-mini) | 2026-09-09 | Subscription; no official public API | Trained with Warner, BMG and Believe licences; adds song editing and mashups; older models retired; mixed reviews | https://suno.com/blog/introducing-v6 [official]; https://boingboing.net/2026/09/16/mixed-reviews-for-ai-music-generator-sunos-industry-approved-new-model.html [benchmark/review] |
| Udio | — | — | Downloads disabled since October 2025; licensed relaunch still pending. **Do not plan around it** | https://jackrighteous.com/blogs/ai-creator-tools/udio-ai-music-review-2026-downloads-rights-workflow [unverified] |

**Open-source audio:**

- **Kokoro-82M** (Apache-2.0): CPU or small GPU, English default, no cloning.
- **Qwen3-TTS** (Apache-2.0): clones from about 3 s of audio. The most-cited all-rounder.
- **Chatterbox** (MIT, 23 languages): **reported retired or unmaintained**.
- **Higgs Audio V3**: 100+ languages, non-commercial.
- **VibeVoice**: multi-speaker podcasts, research use.
- **F5-TTS**: still used for cloning.

Sources: https://www.cekura.ai/blogs/open-source-tts [unverified]; https://localaimaster.com/blog/best-local-tts-models [unverified].

**Music:** **ACE-Step 1.5** (released 2026-01-28, MIT, **under 4 GB VRAM**, about 10 s per song on a 3090; cover, repaint, vocal-to-BGM, LoRA). Source: https://arxiv.org/abs/2602.00744 [official].

**Video-to-audio foley:** **HunyuanVideo-Foley XXL** (about 12 GB with offload; fits the 3060). MMAudio and ThinkSound are older alternatives. Sony Woosh SFX (May 2026) is non-commercial. Source: https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley [official].

**Speech-to-text:**

- **Parakeet TDT 0.6B v3** (CC-BY-4.0): the best word-timestamp accuracy and speed for 25 European languages.
- **Whisper large-v3-turbo** via faster-whisper or WhisperX: needed for **Hindi/Hinglish** and 99 languages.

Sources: https://openwhispr.com/blog/parakeet-vs-whisper-vs-nemotron [unverified]; https://huggingface.co/openai/whisper-large-v3-turbo [official].

---

## 5. AI editing tools and agents

| Tool | 2026 state | Source |
|---|---|---|
| **CapCut** | Seedance 2.5 in CapCut PC (2026-08-07), timestamp/region/layer edits, 180 s Long Video Mode (Pro), Seedream 5.5. Seedance 2.6 arrives here first. Invisible watermark, C2PA and visible AI labels | https://www.capcut.com/resource/seedance-2-5-is-now-on-capcut-pc [official] |
| **Descript Underlord** | Agentic co-editor. January 2026 overhaul runs on Claude; 30%+ of projects use it. November 2026: Animate Text, Generative Layouts, Underlord Skills. Credit cost is non-deterministic | https://www.descript.com/blog/article/descript-updates-oct-2026 [official]; https://claude.com/customers/descript [official] |
| **OpusClip** | Long-to-short clipping, AI Producer | https://www.opus.pro/blog/best-ai-video-editors [official/vendor] |
| **Submagic** | Captions plus "Iris" AI editor; **remote MCP server** | https://www.submagic.co/llms.txt [official] |
| **Instagram Edits** | Free, 4K, no watermark. Edits Plus is the paid tier for AI and cloud | https://www.opus.pro/blog/best-instagram-reels-editing-apps [unverified] |
| **Adobe** | Premiere: Generative Extend (up to +2 s video, +10 s audio), on-device Object Mask (January 2026), new colour (April 2026), **AI Assistant / Creative Agent** public beta (2026-06-18). Firefly hosts 30+ partner models (Kling 3.0, Veo 3.1, Nano Banana, Runway Gen-4.5; Muse "soon") | https://news.adobe.com/news/2026/06/adobe-unveils-major-expansion [official]; https://techcrunch.com/2026/06/18/adobe-adds-its-ai-assistant-to-premiere-illustrator-and-indesign [benchmark/review] |
| **DaVinci Resolve 21 / 21.1** | 21 (final June 2026): AI IntelliSearch (faces, objects, dialogue), Face Reshaper/Age, CineFocus, SlateID, Photo page. **21.1 (2026-09-08): AI-assistant integration with Claude, Claude Code and Codex (Studio-only)**. Magic Mask and Film Look Creator are Studio-only | https://www.blackmagicdesign.com/media/partial/release/20260908-03 [official]; https://phoronix.com/news/DaVinci-Resolve-21.1 [benchmark/review] |
| **Runway** | Aleph 2.0 + Edit Studio for multi-shot video-to-video edits | see section 1 |
| **Luma Ray 3.2 / LTX 2.3 Reframe** | AI reframe 16:9 ↔ 9:16 with outpainting | see section 1 |
| **Topaz** | Interpolate (used by Arcads "Smooth motion" for 60 fps) | arcads (above) [unverified] |

**Code and agent stack (most relevant to this agent):**

- **HyperFrames** (heygen-com/hyperframes, Apache-2.0, mid-April 2026): turns HTML/CSS/JS into deterministic MP4 through a headless browser. Install with `npx skills add heygen-com/hyperframes`. Has a HeyGen-hosted MCP and an optional $25/mo Studio Pro. https://github.com/heygen-com/hyperframes [official]; https://developers.heygen.com/hyperframes-overview [official]
- **Remotion:** **Agent Skills** (January 2026, `npx skills add remotion-dev/skills`). The **hosted MCP is deprecated**, with shutdown no earlier than 2026-08-31. Version 4.0.5xx is current; 5.0 is unreleased and a licence change is queued. https://www.remotion.dev/docs/ai/skills [official]; https://autoae.online/blog/remotion-updates-2026 [unverified]
- **OpenMontage** (calesthio/OpenMontage, AGPL reported): agentic production system inside Claude Code/Cursor. 12 pipelines, 52 tools, an approval dashboard and reference-video grounding. #1 on GitHub Trending in June 2026. https://github.com/calesthio/OpenMontage [official]
- **MCP editors over ffmpeg:**
  - **Kinocut / mcp-video** (Apache-2.0, v2.4): checks edits before ffmpeg runs, writes to a new file unless overwrite is allowed, integrates HyperFrames.
  - **MakeMyClip editor** (MIT, v0.7.1): silence and retake removal, local whisper.cpp, export to FCP/Resolve/Premiere XML.
  - **CutVoke** and **WeftCut**: desktop multi-track timelines that an agent drives through MCP.
  - **Awesome list:** https://github.com/Djackey/awesome-ai-video-editing-abo3skralmasaoodi
  - Repos: https://github.com/KyaniteLabs/mcp-video, https://github.com/MakeMyClip/editor, https://github.com/frankShan001/CutVoke [official repos, maturity unverified]
- **ComfyUI** is still the local runtime for Wan, LTX, Hunyuan and FLUX. NVIDIA's RTX guide covers LTX-2 on GeForce: https://www.nvidia.com/en-gb/geforce/news/rtx-ai-video-generation-guide [official]

---

## 6. Prompting best practices (2026)

### General structure that works across models

[benchmark/review: https://genra.ai/blog/ai-video-prompts-that-actually-work-2026-guide, https://heyperai.com/blog/ai-video-prompt-guide, Google Veo guide https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 [official]]

1. **Shot spec first:**
   - shot size (ECU / CU / MS / WS)
   - lens feel (35 mm, 85 mm, macro)
   - camera move (dolly-in, truck left, orbit 90°, crane up, handheld, locked-off)
   - speed
2. **Subject** with a fixed identity block (age, hair, wardrobe, distinctive marks), **copied word-for-word** into every shot.
3. **Action** as a timed beat, e.g. "0–3 s: she turns; 3–6 s: smiles".
4. **Environment and light:** time of day, key-light direction, practicals, colour temperature. Ask for neutral or cool white balance (no yellow tint).
5. **Audio block** for audio-native models: `Dialogue: "…"` in quotes, `SFX:` and `Ambience:`. Say "no music" or "no subtitles" explicitly. Seedance 2.5 was tuned to cut unwanted subtitles and BGM, but still state it.
6. **Style / finish:** film stock or grade, "photoreal, no CGI sheen".
7. **Negatives:** keep them short. Ban on-screen text, logos, extra fingers, morphing and burned-in captions.

### Model-specific notes

- **Veo 3.1:** Google's formula leads with **cinematography**, then subject, action, context, ambiance. Use first/last frame and "ingredients" (reference images) for continuity. Clips are 8 s, so plan 8 s beats. [official]
- **Kling 4.0 / 4.5:**
  - Lead with **the subject**; camera language is a later block.
  - The moves Kling renders most stably are push-in, pull-out, pan, tracking and orbit.
  - Prompts can run to 8k tokens, and short prompts get auto-expanded, so be explicit to stop it inventing.
  - Use Elements (up to 7) for recurring characters and products, and keyframes (up to 10) for state changes.
  - Depth-map or white-model reference clips control motion. [benchmark/review: fal]
- **Seedance 2.5 / 2.6:**
  - Use **timestamped segments** ("0–5 s: …").
  - **Tag every reference with its role**, e.g. "@Image 1 = character design, @Image 2 = location, @Video 1 = camera motion, @Clay Render 1 = blocking".
  - Bind 1–8 subjects explicitly by number.
  - Say "single continuous take" or name the shot cuts.
  - For edits, state what must stay unchanged ("adjust only the camera movement").
  - For extends, say what continues (characters, scene, style, sound). [official]
- **Muse Video 2 / Omni Flash 1.2:** multi-turn editing. Generate, then issue small, targeted change requests instead of re-rolling.
- **Image models:**
  - Nano Banana 3: give exact HEX values and font names; ask for an alpha or SVG layer when you need a cut-out.
  - GPT Image 2.6: the best pick for exact text and brand colour.
  - Avoid small text at 1K on Nano Banana; render 2K+.

### Character consistency playbook

1. Build a **character sheet** first: front, 3/4 and profile, plus full body, on a neutral background. Generate it with Nano Banana 3 or FLUX 3 Klein (up to 10 refs), or Soul ID for a real person.
2. Feed it as a reference in every generation: Kling Elements, Seedance @Image tags, Veo ingredients, Wan 3.0 first frame.
3. Keep the identity text block identical in every prompt. Never paraphrase it.
4. Chain shots: use the **last frame of shot N as the first frame of shot N+1** (Veo, Wan 3.0, Luma keyframes).
5. Prefer one long multi-shot generation (Seedance 30 s, Kling 45 s, PixVerse 60 s) over many separate clips when the same cast appears.
6. QA every frame for face drift, hands (mascot rule: mittens) and wardrobe changes. Re-roll only the failing shot.

---

## 7. Upscaling, interpolation, matting and background removal (open source)

| Task | State of the art | 12 GB notes | Source |
|---|---|---|---|
| **Video upscale (quality)** | **SeedVR2** (ByteDance, Apache-2.0): best real-world restoration | Heavy; the GGUF Q4 build claims 8 GB (vendor claim). Use tiling and short chunks | https://invideo.io/blog/ai-video-upscalers/ [benchmark/review] |
| **Video upscale (speed)** | **FlashVSR**: 3–4× faster than SeedVR2 | **6–10 GB measured on an RTX 3060 12 GB.** The default for local 720p → 1440p/4K | https://www.videoproc.com/video-editor/open-source-video-upscaler.htm [benchmark/review] |
| Clean-footage upscale | BasicVSR++, Real-ESRGAN (per frame, can flicker) | Light | https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/real-esrgan-basicvsr-ott-archive-upscaling [unverified] |
| Image upscale | Nano Banana 3 to 8K (paid); SeedVR2 image mode; Real-ESRGAN | — | see above |
| **Frame interpolation** | **RIFE** (Practical-RIFE 4.x, ncnn-vulkan): the robust default. GIMM-VFI is better on complex motion but slower. GMFSS for anime | RIFE is fast on a 3060 | https://github.com/hzwer/Practical-RIFE [official]; https://github.com/TNTwise/REAL-Video-Enhancer [official] |
| **Video matting (people)** | **MatAnyone 2** (CVPR 2026, NTU S-Lab licence, so check commercial terms). RVM (GPL-3.0) is the light real-time fallback | Fits | https://gaga.art/blog/matanyone-2/ [unverified] |
| **Segmentation / tracking** | **SAM 3.1** (Meta, 2026-03-27): text-prompted segment and track, up to 16 objects per pass; 848M params. Use it to make the mask, then MatAnyone 2 to refine the alpha | Fits | https://ai.meta.com/blog/segment-anything-model-3 [official] |
| **Still background removal** | **BRIA RMBG 3.0** (claimed to beat BiRefNet; vendor claim; release 2026-11-10 unverified; licence non-commercial or paid). BiRefNet (MIT) is the free default. Nano Banana 3 / Seedream 5.5 / Qwen-Image-2.1 can output RGBA natively | Fits | https://studio.aifilms.ai/blog/bria-rmbg-3-open-source-vfx-background-removal [unverified] |
| AI reframe | Luma Ray 3.2 Reframe, LTX 2.3 Reframe (paid/hosted) | — | arcads [unverified] |

---

## 8. Pick this tool for this job

| Job | First choice | Backup / cheap | Local (3060) |
|---|---|---|---|
| Realistic person, dialogue, ad, 10–30 s | **Seedance 2.5** (2.6 once the API opens) | Kling 4.0 | — |
| Top overall quality, 720p acceptable | **Muse Video 2** ($0.08/s), then upscale with FlashVSR | Gemini Omni 1.2 Flash | — |
| Stylised, cinematic or multi-shot with a recurring cast | **Kling 4.0** (Elements) / Kling 4.5 for long takes | Seedance 2.5 | — |
| Exact first and last frame (morph, transition, loop) | **Wan 3.0** (cheap) | Veo 3.1, Luma Ray 3.2 keyframes | Wan 2.2 FLF |
| 8 s atmospheric or landscape shot with native audio | **Veo 3.1** (Lite for cost) | Omni 1.2 Flash | LTX-2 Q4 |
| 45–60 s single take | Kling 4.5 Preview / PixVerse V7 (beta) | Seedance extend | — |
| Edit existing footage (relight, restyle, add/remove objects) | **Runway Aleph 2.0** | Muse Video 2 edit, Seedance edits, HappyWan Edit | — |
| Reframe 16:9 → 9:16 with outpainting | Luma Ray 3.2 Reframe | LTX 2.3 Reframe | Crop + face-track (ffmpeg) |
| Cheap b-roll, textures, loops | Wan 3.0 / Hailuo 2.3 Fast | — | **Wan 2.2 A14B Q4 + 4-step LoRA** |
| Talking avatar from a photo, long | **OmniHuman 2.0** (300 s) | Hedra Avatar, HeyGen Avatar V | MuseTalk on a Wan or Hunyuan clip |
| Re-lip real footage to new audio | **ElevenLabs Lipsync** / HeyGen | Higgsfield Speak 2.0 | **MuseTalk** (LatentSync needs 18 GB+) |
| Corporate presenter | Synthesia Express-3 | HeyGen | — |
| Image with exact text or brand colour | **GPT Image 2.6** | Ideogram 4.0 | Ideogram 4.0 / Z-Image |
| Image edit, layers, cut-out, SVG, 8K upscale | **Nano Banana 3** | Seedream 5.5 (RGBA, 100 rounds) | FLUX 3 Klein / Qwen-Image-2.1 |
| Character sheet / multi-reference | Nano Banana 3, FLUX 3 Klein (10 refs) | Soul ID (real person, Higgsfield) | FLUX 3 Klein INT8 |
| Voiceover (English and default) | **Gemini Leda** (3.x Flash TTS; cheap until 12-31) | Eleven v4 | Kokoro / Qwen3-TTS |
| Expressive acting / cast voices | **Eleven v4** with audio tags | Eleven v2 for Indian voices | Qwen3-TTS clone |
| Music bed | **ElevenLabs Music v2.5** (API, licensable) | Suno v6 (manual, no API) | **ACE-Step 1.5** |
| SFX / foley | ElevenLabs SFX v2 (custom per moment) | — | HunyuanVideo-Foley (offload) |
| Transcription with word timestamps | — | — | **faster-whisper large-v3-turbo** (Hinglish), Parakeet v3 (European languages) |
| Upscale 720p → 1080p/4K | Topaz (paid) | Nano Banana 3 (stills) | **FlashVSR** (speed) / SeedVR2 (quality) |
| 24 → 60 fps | Topaz Interpolate | — | **RIFE 4.x** |
| Person cut-out in video | — | — | **SAM 3.1 → MatAnyone 2** |
| Motion graphics / kinetic type / UI | — | — | **HyperFrames** (default), Remotion |
| Long-form to shorts | OpusClip | Descript | Own pipeline: whisper + LLM ranking + ffmpeg |

## 9. Open-source models for 12 GB VRAM (RTX 3060), short list

- **Video gen:** Wan 2.2 TI2V-5B · Wan 2.2 A14B GGUF Q4_K_M + 4-step LoRA (about 5 min/clip) · LTX-2/2.3/2.5 GGUF Q4_K_S (tight; with audio) · HunyuanVideo 1.5 (Wan2GP / GGUF)
- **Image:** FLUX 3 Image Klein (FP8/INT8) · FLUX.2 [klein] 4B · Z-Image-Turbo · Qwen-Image-2.1 FP8/GGUF (non-commercial caution) · Ideogram 4.0 (quantized, unverified)
- **Lip-sync / avatar:** MuseTalk · (Hallo2 / EchoMimic for portrait animation)
- **TTS:** Kokoro-82M · Qwen3-TTS · F5-TTS · (Chatterbox, unmaintained)
- **Music:** ACE-Step 1.5 (under 4 GB)
- **Foley:** HunyuanVideo-Foley XXL with offload (about 12 GB) · MMAudio
- **STT:** faster-whisper large-v3-turbo · Parakeet TDT 0.6B v3
- **Upscale / interpolation:** FlashVSR (6–10 GB) · SeedVR2 GGUF (tiled) · Real-ESRGAN · RIFE
- **Matting / segmentation:** SAM 3.1 · MatAnyone 2 · RVM · BiRefNet · rembg

---

## 10. ACTIONABLE RULES FOR A VIDEO-MAKING AI SKILL

1. **Never call Sora.** The app and API are shut down (API since 2026-09-24). Delete Sora from model lists, prompts and fallbacks.
2. **Ask before any paid generation.** Show the exact prompt, model, resolution, duration and quoted cost (credits or $), and wait for "yes". This applies to 2-credit tests too.
3. **Re-check prices at run time.** Read the Higgsfield Generate-button quote or the provider's live pricing page. Third-party prices in this report disagree by up to 3×, and launch discounts expire (Kling 4.5 on 12-21, Muse on 12-22).
4. **Gemini TTS doubles in price on 2027-01-01** ($9 → $18 per M audio tokens on 3.8 Flash TTS). Batch VO before then where possible, and update any cost estimates.
5. **Default video routing:** realism or dialogue → Seedance 2.5. Stylised or recurring cast → Kling 4.0. First/last-frame control → Wan 3.0. Top quality at 720p → Muse Video 2. Short atmospheric shot → Veo 3.1 Lite/Fast or Omni 1.2 Flash.
6. **Draft cheap, final once.** Prompt tests go at 480p draft modes (Seedance, Kling 4.5) or Kling 3.0 Turbo, and only with user approval. Never deliver drafts. Render the final at full quality.
7. **Treat 720p-native models as plates, not finals.** Upscale Muse, Omni and Seedance 720p output with FlashVSR, or SeedVR2 for hero shots, before compositing into 1080p/4K. Check 100% crops.
8. **Locally, use one heavy model at a time on 12 GB.** Wan 2.2 A14B GGUF Q4_K_M plus the 4-step LoRA, or LTX Q4_K_S. Put models on an SSD, and set reserved-VRAM and offload. Budget about 5 min per 4–5 s clip.
9. **Detect the GPU first** (nvidia-smi). If VRAM is under 12 GB or CUDA is missing, route generation to APIs and run whisper on CPU.
10. **Use the prompt skeleton** shot → subject identity block → timed action → environment/light → audio block → style → short negatives. Put camera first for Veo and subject first for Kling.
11. **Use specific camera verbs** (dolly-in, truck, orbit 90°, crane, locked-off, handheld) with a speed. Avoid vague phrasing like "camera moves toward".
12. **Copy the character identity block word-for-word** into every shot prompt. Pair it with the same reference images (Kling Elements, Seedance @Image tags with roles, Veo ingredients).
13. **Chain continuity:** extract the last frame of shot N with ffmpeg (`-sseof -0.05 -frames:v 1`) and pass it as the first frame of shot N+1.
14. **Prefer one multi-shot generation** (Seedance 30 s, Kling 45 s) over many disconnected clips when the same character appears across beats.
15. **Seedance prompts:** timestamp the segments, tag each reference with its role, and for edits state what must stay unchanged.
16. **Ban burned-in text, subtitles and music in generated clips** ("no captions, no on-screen text, no background music"). Captions and music are added in code, so they stay editable and match the audio.
17. **Generated audio is a stem, not the mix.** Extract it, then re-mix dialogue, SFX and music with ducking. Level the VO to −16 LUFS and the bed about 19 dB under.
18. **Images:** exact text or brand colour → GPT Image 2.6. Cut-outs, layers, SVG or 8K → Nano Banana 3 (alpha output skips a matting step). Render text-bearing images at 2K+, never 1K.
19. **Cut-outs from video:** SAM 3.1 (text prompt such as "person") → MatAnyone 2 for the alpha → composite in HyperFrames/ffmpeg. For stills, use model-native RGBA or BiRefNet/rembg.
20. **Lip-sync locally with MuseTalk on 12 GB.** LatentSync 1.6 needs 18 GB+. For paid jobs, use ElevenLabs Lipsync or HeyGen to re-lip real footage, and OmniHuman 2.0 for long photo-to-avatar.
21. **For AI actors who speak, generate dialogue natively** (Seedance, Kling, Omni, Muse) rather than running a post lip-sync pass. Whisper-check that the spoken words match the script.
22. **Use whisper large-v3-turbo for Hinglish/Hindi** and keep the Roman-script captions. Parakeet v3 only covers European languages.
23. **Voice:** default Gemini Leda. For expressive acting, use Eleven v4 with audio tags. Indian voices still need an A/B against Eleven multilingual_v2 by ear before choosing. Tags count as billed characters.
24. **Music:** ElevenLabs Music v2.5 via API for licensable beds. music_v1 is removed on 2027-01-31, so update scripts. ACE-Step 1.5 is the local fallback. Never depend on Udio, and use Suno only by hand (no API).
25. **SFX:** generate a custom ElevenLabs SFX v2 sound per moment (22–30 s cap). Vary sounds and avoid repeated booms and pings. HunyuanVideo-Foley is a local option for synced foley.
26. **Interpolate with RIFE** only when motion needs 60 fps (UI scrolls, sports). Generated 24 fps cinematic clips stay at 24/25/30. Never interpolate across cuts.
27. **HyperFrames is the motion-graphics default.** Install its agent skills. Use Remotion via Agent Skills only: **do not configure Remotion's hosted MCP**, which is deprecated.
28. **Reuse proven ffmpeg MCP or editor patterns** (Kinocut's guarded edits: validate first and never overwrite inputs; MakeMyClip's transcript cuts) rather than writing new fragile pipelines. Write outputs to new files.
29. **For Resolve-centric users,** 21.1 Studio's AI-assistant integration works with Claude Code. Export EDL/FCPXML timelines when the user wants to finish in an NLE.
30. **Check licences before commercial use:**
    - MiniMax H3 weights exclude US/EU/UK/KR.
    - Qwen-Image-2.1 is research-only.
    - MatAnyone 2 uses the S-Lab licence.
    - RVM is GPL.
    - Wan 2.2, HunyuanVideo-Foley terms, FLUX Kommunity (Klein) and Ideogram 4.0 (commercial) are fine with caveats.
31. **Provenance:** Nano Banana 3, Gemini and CapCut outputs carry SynthID or C2PA. Don't strip watermarks from visuals. The Gemini TTS end-static strip is an audio cleanup and stays.
32. **QA every generated clip** frame by frame (contact sheet at 2 fps) for face drift, hands, morphing text, physics and left/right mistakes. Re-roll only the failing shot, after approval.
33. **Prefer multi-turn edit models** (Muse Video 2, Omni 1.2 Flash, Seedance edit, Aleph) to fix a nearly-good clip. A full re-roll costs more and loses what worked.
34. **Use the reference-heavy models properly.** Seedance takes up to 50 refs and Kling up to 15. Clay or white-model and depth reference clips give precise blocking and camera paths. Pre-viz them cheaply in HyperFrames/Three.js or Blender before paying.
35. **Run the trend pass every 14 days.** Re-check the Artificial Analysis video leaderboard, the Higgsfield model list and vendor changelogs. Things expected in the next window: Seedance 2.6 API, Seedance 3.0 (reported about 2027-02-06), Kling 4.5 GA, a possible Veo 4 / Omni 2, Remotion 5.

---

### Source-quality caveat

Official sources were reachable for Seedance 2.5, Nano Banana 3, ElevenLabs v4, Suno v6, FLUX 3 Klein, Ideogram 4.0, SAM 3, HyperFrames, Remotion Skills, Resolve 21.1, Veo 3.1 Lite, Cartesia and Gemini TTS pricing.

The following come mainly from aggregators: Higgsfield credit tables, Kling 4.5 details, Wan 3.0 status, Omni Flash pricing, HeyGen Avatar V pricing, OmniHuman 2.0, Synthesia Express-3, Eleven Lipsync, BRIA RMBG 3.0, the Muse Video 2 price, and all VRAM and speed figures for local models. Verify these before spending money or promising timings.
