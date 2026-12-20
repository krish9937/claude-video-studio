<!-- freshness: verified=2026-12-20 ttl=180 topic=animation-styles -->
# Decode every animation look into working recipes

Almost every animation style is controlled by three things you can set on purpose. The first is **cadence**: how long each drawing or pose is held (on ones, twos or threes). The second is **medium marks**: line, texture, paper, halftone, fingerprints and grain. The third is **reference**: a locked style frame or character sheet that the video model animates instead of inventing. AI video models are weak on the first two. Left alone they produce smooth, glossy, slightly 3D motion. They are strong on reference-driven motion, organic physics and photoreal plates. The reliable 2026 recipe for almost any stylised look has four steps:

1. Generate a style keyframe with an image model.
2. Animate it image-to-video with a motion-only prompt (Seedance 2.5, Kling 4.0, Veo 3.1 and similar).
3. Put the cadence and texture back in post: frame-step to 12 or 8 fps, then add paper, grain and halftone overlays.
4. Build typography, UI, data and exact timing in code (HyperFrames/GSAP or Remotion), not in the model.

Higgsfield is best understood as a preset and routing layer on top of those models. It has about 65 named camera moves, about 100 VFX templates, 45 one-tap viral presets, 22 explainer art styles, 33 photographic Soul styles and roughly 230 Marketing Studio motion-graphics presets. Its CLI exposes only part of this: web camera and VFX tiles cannot be called by ID, so for agent work camera moves are written into the prompt. Studio names (Ghibli, Pixar, Spider-Verse, LEGO) should never appear in prompts. Describe the traits instead. That is both the IP-safe route and the one that avoids Higgsfield's `ip_detected` refusals. One caution: many per-style recipes below are practitioner knowledge, not tested sources, and are tagged as such.

**How to read the entries.** Each entry gives the *look*, an *AI route*, a *code/traditional route* and *pitfalls*. A link means the claim is sourced. **(P)** marks a practitioner recipe that is uncited and untested in this research; treat it as a starting value and test it on a sample clip first. **(V)** marks a claim whose only source is a vendor or affiliate blog. All ffmpeg strings are untested here.

## Three levers (cadence, marks, reference) decide most looks

**Cadence is the biggest single tell.** At 24 fps, "on ones" is 24 drawings a second, "on twos" 12 and "on threes" 8. Anime averages threes and jumps to twos or ones for action. US TV usually runs on twos ([ANN lexicon](https://AnimeNewsNetwork.com/encyclopedia/lexicon.php?id=61)). The stylised-CG wave runs on the same logic. *Into the Spider-Verse* was "done primarily on twos" ([Slashfilm](https://slashfilm.com/into-the-spider-verse-technique)). *Puss in Boots: The Last Wish* put the hero on twos and the Wolf on ones so the villain "pulls him back to reality" ([AWN](https://www.awn.com/animationworld/puss-boots-last-wish-returns-its-fairy-tale-illustration-roots)). *Loving Vincent* ran its painted frames at 12 fps ([Hollywood Reporter](https://www.hollywoodreporter.com/behind-screen/how-loving-vincent-created-animated-film-van-goghs-iconic-style-1067364)). AI models default to smooth motion that is effectively on ones. Community practice is therefore to keep motion coherent in the model and impose the stepped cadence in post rather than prompting for it ([invideo FAQ](https://invideo.io/faq/can-ai-video-generators-produce-anime-style-animation/)). ComfyUI even has a dedicated "2-koma" frame-hold node ([comfy.icu](https://comfy.icu/node/AIMZ_CelAnimationRate)). Stepping also hides AI micro-morphing: frame-to-frame change reads as intentional "boil" instead of flicker.

The universal stepping toolkit (P, untested) works in every tool:

| Tool | On twos | On threes |
|---|---|---|
| ffmpeg (24 fps) | `-vf "fps=12,fps=24"` | `-vf "fps=8,fps=24"` |
| ffmpeg (30 fps) | `-vf "fps=15,fps=30"` | `-vf "fps=10,fps=30"` |
| GSAP / HyperFrames | `ease:"steps(n)"` or `tq = Math.floor(t*12)/12` | `Math.floor(t*8)/8` |
| Remotion | props from `Math.floor(frame/2)*2` | `Math.floor(frame/3)*3` |
| After Effects | Posterize Time 12 | Posterize Time 8 |
| Blender | Stepped F-curve modifier, step 2 | step 3 |

In Blender, the Stepped F-curve modifier's Step Size sets how chunky motion is. The purist route is to key by hand with Constant interpolation and motion blur off ([Blender Artists](https://blenderartists.org/t/i-want-to-truly-animate-on-2s-anyone-know-how/1287638)). A "Stop Motion Style Animator" add-on automates decimation plus noise ([Blender Extensions](https://extensions.blender.org/add-ons/stop-motion-style-animator/)).

**The RIFE conflict is a pipeline rule, not a detail.** Frame interpolation (RIFE, fps_boost) and stepping are opposites. Apply RIFE only to photoreal, 3D, product and synthwave shots. Never apply it to drawn, painted, pixel, clay or cut-paper shots, because it undoes the look and blurs pixel art (P). This changes the current pipeline habit of GPU-upscaling plus RIFE on every Higgsfield clip.

**Name the medium, not the label.** The most common failure in AI 2D is drift into smooth 3D or "2.5D". Prompting "anime style" without naming the medium makes the model default to a realistic or 3D render. The fix is to write "hand drawn 2D anime, clean line art, flat cel shading, painted background" and to delete "cinematic", "realistic" and "ultra detailed" ([Bandicam](https://www.bandicam.com/ai-video-prompts/animation-video-prompts/); [VideoAI.me](https://videoai.me/blog/how-to-make-ai-anime-videos-2026)). The same principle covers art media: name palette, light source, contrast, texture and atmosphere rather than relying on the style word ([Dreamina](https://dreamina.capcut.com/ja-jp/ai-image/ai-linocut-print-prompts)).

**Reference beats text.** Image-to-video animates a locked frame, so the model spends its effort on motion instead of re-guessing style ([invideo](https://invideo.io/blog/image-to-video-ai/)). A flat-lit 2D character sheet helps. A photographic reference pulls output toward 3D ([Atlas Cloud](https://www.atlascloud.ai/blog/guides/seedance-2.0-animation-2d)).

Two universal prompt skeletons cover nearly everything:

- **Stylised** (P): `[technique name, no IP] + [subject + material imperfections] + [one simple action, start→end state] + [set + lighting + lens] + [cadence: "on twos / stepped 12fps" or "smooth 24fps feature animation"] + [camera: locked / slow push] + [audio cue]`.
- **Photoreal**: subject → action → scene → light → ONE camera move → style/lens → audio → constraints. This matches Google's Veo components ([Google Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)) and BytePlus's Seedance formula ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md)).

For image-to-video, the prompt describes motion and camera only and does not re-describe the frame. Phrase things positively ("tack sharp", not "no blur"), because most models have no negative prompt (local `higgsfield-generate` prompt-engineering reference).

## 2D and anime: 25 hand-drawn looks, each built from timing plus line

The 2D family splits on two axes: timing (ones, twos, threes, or a mix) and line/colour treatment (clean cel, visible pencil, or no outline at all). A universal AI prefix (P), placed first in the prompt, is: `hand-drawn 2D animation, traditional cel animation, clean ink line art, flat cel shading with 2-tone shadows, painted background, animated on twos/threes, held key poses, limited animation`. Leave out `3D render, CGI, photorealistic, glossy, smooth 60fps motion, cinematic realism, bokeh`, except for the Shinkai-like look. Always go image-to-video from a still made in the target style.

Seedance's own 2D guidance supports this ([Atlas Cloud](https://www.atlascloud.ai/blog/guides/seedance-2.0-animation-2d)):

- Put the style declaration first.
- Ask for "held frames, not constant motion", "punchy anime timing" and "held key pose".
- Keep one action per clip.

Its failure table maps each problem to a fix:

| Failure | Fix |
|---|---|
| Line boil | Use thicker, simpler lines |
| Colour crawl | Use a limited, high-contrast palette |
| Over-smoothing | Ask for punchy key poses and holds |
| Identity drift | Use reference images |
| Hand and limb melt | Use simple hand poses and hide gestures in cuts |
| Flicker | Expect it: flat art exposes flicker more than 3D does |

Kling lists 34 cartoon styles it can produce, from Rubber Hose and Mid-Century Modern to Chibi, Ink Cartoon, Paper Cut and Pencil Sketch. Its advice is to name the features to keep when converting a photo, because small details drift ([Kling](https://kling.ai/blog/cartoon-styles-for-ai)). Kling also recommends generating an anime reference with its own image model first and describing original characters rather than copied names ([Kling](https://kling.ai/blog/kling-ai-anime-video-prompts)). For still keyframes, Midjourney's `--niji` (Niji 7) responds to era words such as "1990s anime" and "retro anime screencap, cel-shaded, VHS color palette" ([Niji 7 guide](https://nijijourney.com/blog/niji-7-prompting)).

### Anime and sakuga

**TV anime.** Look: a base of threes, held cels with mouth flaps, pans across still art, 2–3-tone hard-edged cel shading (P). Anime adopted limited animation for both cost and style ([Wikipedia](https://Www.Wikipedia.org/wiki/Limited_animation)). AI: "2000s TV anime screencap, 3-frame limited animation, cel shading, hard shadow edges, simple BG pan" (P). Code: step the AI clip to 8 fps and keep camera pans smooth by stepping only the character layer through a SAM/rembg matte (P). Pitfall: output too smooth, so add "held cel, limited animation" and step in post.

**Theatrical anime.** Look: more ones and twos, three shadow tones, heavy compositing ("satsuei": glow, gradients, diffusion) (P). AI: "anime feature film still, detailed cel shading with 3 shadow tones, compositing glow, painted BG, dramatic rim light" (P). Code: add bloom as a blurred screen-blended copy, plus gradient overlays. Pitfall: drift to 3D.

**Sakuga action.** Look: bursts of full animation inside limited shows. Smears are stretched drawings on screen for a few frames that fake extra in-betweens ([brush.ninja](https://brush.ninja/glossary/animation/smears)). Impact frames are monochrome or stylised flashes that sell a hit ([Sakuga Design Club](https://skool.com/sakuga-design-club-8919/sakuga-glossary)). Frame-rate modulation inside a scene is itself expressive ([Animetudes](https://animetudes.com/2020/05/17/animation-and-subjectivity-towards-a-theory-of-framerate-modulation/)). Higgsfield's anime page tells you to prompt for speed lines, impact frames and smears, and recommends Kling 4.0 for dynamic anime ([Higgsfield](https://higgsfield.ai/ai-anime-video-generator)). AI: "sakuga fight, smear frames, impact frame flash, speed lines, debris chunks, dynamic foreshortening, held anticipation pose then burst" (P). Code (P):
- *Impact frames.* Cut 2–4 frames in edit; ffmpeg `negate`, `hue=s=0` plus a `curves` threshold; AE Invert + Threshold + CC Radial burst.
- *Smears.* A one-frame scaleX 1.5–2 stretch or a ghosted "multiples" copy along the arc.
- *Speed lines.* Radial lines regenerated every 2 frames.
- *Cadence.* Mix ones for the burst with threes for talking.

Pitfall: no source shows models reliably producing true smears or impact frames, so plan to build them in the edit.

**Kanada-like, Itano-circus-like, Obari-like, Yutapon-like FX.** These are named animator signatures the industry adopted as terms ([ANN](https://www.animenewsnetwork.com/feature/2015-09-30/the-joy-of-sakuga/.93579)). Itano's missile-barrage choreography was named in a 1982 interview ([Wikipedia](https://wikipedia.com/wiki/Ichiro_Itano)). Trait descriptions and prompts (all P):
- *Kanada-like.* Angular flat-colour flames and explosions, lightning shapes, irregular snap timing. Prompt: "angular geometric flames, flat-colour explosion shapes, 1980s anime effects animation, no particles".
- *Itano-like.* "swarm of missiles with curling flat cel smoke trails, corkscrew paths, camera weaving through".
- *Obari-like.* An extreme foreshortened fist-to-lens pose. Use a still with a slow push-in, because hands melt.
- *Yutapon-like.* Cube-shaped debris. In code, flat two-tone cubes spinning on twos.

Pitfall: effects drift into volumetric photoreal smoke, so say "flat cel, 2-tone".

**Trigger/Gainax-inspired.** Imaishi's work is "fast and frantic", and *Kill la Kill* masks very limited animation "with sheer style and bravado" ([All The Anime](https://blog.alltheanime.com/trigger-happy-the-works-of-hiroyuki-imaishi/)). AI: "bold thick outlines, saturated neon primaries, extreme perspective, triangular shape language, giant kinetic typography, punchy held poses" (P). Code: giant type slams in HyperFrames, held poses with shaking BG, stepped timing (P). Pitfall: too much motion becomes mush, so lean on holds and camera shake.

**Ghibli-inspired (no IP).** Look: Miyazaki's *ma*, the intentional emptiness where characters "just sit for a moment" ([RogerEbert.com](https://www.rogerebert.com/interviews/hayao-miyazaki-interview)), and his warning that nonstop action "is just busyness" ([Far Out](https://faroutmagazine.co.uk/hayao-miyazaki-embraces-slow-cinema/)). Also soft cel with 1–2 shadow tones, coloured low-contrast lines, gouache backgrounds, big cumulus, wind in grass, food glistening (P). AI: "hand-painted gouache background, soft cel shading, gentle pastoral countryside, cumulus clouds, wind through tall grass, warm afternoon light, quiet held moment, 1990s Japanese animated feature" (P). Code: AI painted BG plates split into 3–5 depth layers for a parallax multiplane, slow cloud drift, a grass sway, long holds (P). Pitfalls: never write the studio or character names, which risk `ip_detected`. Generic "Ghibli filter" output reads as kitsch. The pacing (holds) matters as much as the paint.

**Shinkai-inspired.** Look: simulated camera effects (DOF, lens flare) and close attention to light ([TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Creator/MakotoShinkai)). Every *Suzume* shot was colour-corrected separately for live-action-like nuance ([VFX Voice](https://vfxvoice.com/suzume-is-hardly-disastrous-for-makoto-shinkai/)). Magic-hour light marks "time on the cusp" ([BFI](https://www.bfi.org.uk/sight-and-sound/interviews/trading-places-makoto-shinkai-your-name)). AI: "hyper-detailed painted anime background, magic-hour sky gradient, lens flare, light leaks, wet reflective street, dust motes in god rays, bloom, contrail" (P). Code: gradient sky, flare sprites, a bloom copy, drifting dust particles (P). Pitfall: characters turn photoreal, so ask for "simple cel characters against detailed painted BG".

**Chibi / SD.** Kling-tested wording: "chibi style, with a large head and small body" ([Kling](https://kling.ai/blog/cartoon-styles-for-ai)). Look: bodies 2–3 heads tall, bouncy squash timing, sweat-drop emotes (P). Pitfall: proportions drift, so lock them with a reference.

**Webtoon / motion webtoon.** Look: clean digital line, soft gradient shading, glow; animated panels with parallax and particles (P). AI: "Korean webtoon art, clean digital line, soft gradient shading, glow effects" (P). Code: vertical panel scroll with parallax in HyperFrames (P).

### Western classic and TV 2D

**Disney-classic-inspired.** Built on the 12 principles from *The Illusion of Life* (1981) ([Duke handout](https://www.cs.duke.edu/brd/Teaching/Previous/Animation/Papers/principles.pdf)). Full animation on ones and twos, multiplane depth, watercolour BGs (P). AI: "1990s hand-drawn feature animation, full animation, squash and stretch, watercolour painted background, 2D traditional" (P). Pitfall: it slides into feature 3D unless you say "2D traditional". The 12 principles in code (P):

| Principle | How to fake it in code |
|---|---|
| Squash and stretch | Inverse scaleX/scaleY pair at contact |
| Anticipation | Small reverse move before the action |
| Slow in and slow out | Ease curves |
| Arcs | Motion paths |
| Follow-through | Children lag 2–4 frames |
| Exaggeration | `back.out` overshoot |

**Rubber hose (1920s–30s).** Look: jointless noodle limbs, pie-cut eyes, white gloves, rhythmic bounce. Fleischer held onto it until about 1940 ([Wikipedia](https://www.wikipedia.com/wiki/Rubberhose_animation); [Adobe](https://www.adobe.com/uk/creativecloud/animation/discover/rubber-hose-animation.html)). Cuphead is the modern revival reference ([Cartoon Brew](https://www.cartoonbrew.com/cartoon-study/the-rubber-hose-classics-that-inspired-the-cuphead-show-213700.html)). AI: "1930s rubber hose cartoon, black and white, pie-cut eyes, white gloves, noodle limbs, film grain, bouncy dancing" (P). Code: AE RubberHose plugin or SVG bezier limbs bouncing on a two-step beat cycle, then a B&W grade, grain, gate weave and flicker (P). Pitfalls: colour creeps in. The white gloves have a contested minstrel-show origin worth knowing ([Far Out](https://faroutmagazine.co.uk/why-do-cartoon-characters-wear-white-gloves/)).

**UPA / mid-century limited.** Look: flat icon-like shapes, abstract backgrounds, bold flat colour, motion "based on feelings, rather than anatomy" ([Animation Obsessive](https://animationobsessive.substack.com/p/what-the-upa-style-actually-is?open=false)). The limited style was more aesthetic choice than cost saving ([Wikipedia](https://en.wikipedia.org/wiki/Gerald_McBoing-Boing)). AI: "1950s mid-century modern cartoon, flat colour shapes, abstract minimal background, limited animation" (P). Code: this is the one family where pure SVG/CSS looks authentic. Animate only heads and mouths and step the motion (P). Pitfall: per the user's 2026-12-15 feedback, flat code-only visuals read as cheap unless the design is strong.

**Hanna-Barbera-like.** UPA's limited animation was adopted by TV studios, especially Hanna-Barbera ([Wikipedia](https://en.wikipedia.org/wiki/United_Productions_of_America)). Look: animate the head and mouth while the body holds, collar lines, looping BG pans (P). Code: a looping background tile plus held character in GSAP (P).

**Modern flat vector TV.** UPA's lineage runs through McCracken and Tartakovsky ([Animation Obsessive](https://animationobsessive.substack.com/p/what-the-upa-style-actually-is?open=false)). Look: thick uniform outlines, flat fills, Toon Boom/Animate rigs (P). AI: "modern flat vector cartoon, thick uniform outline, flat colours, no gradients" (P). Pitfall: gradients sneak in.

**Cartoon Saloon-inspired.** *Wolfwalkers* was drawn in TVPaint with pencil-imitating brushes. Construction lines were kept deliberately and backgrounds were made in marker, charcoal and pencil on paper ([Frame.io](https://blog.frame.io/2021/05/03/made-in-frame-wolfwalkers/); [CGW](https://www.cgw.com/Publications/CGW/2021/Jan-Feb-March-2021/Between-Two-Worlds.aspx)). The flat look draws on illuminated manuscripts and woodblock prints ([Before & Afters](https://beforesandafters.com/2020/12/16/wolfwalkers-and-the-art-of-staging-shots/)). AI: "flat medieval-manuscript stylised animation, visible pencil construction lines, woodblock texture, charcoal backgrounds" (P).

**Spider-Verse-inspired hybrid.** Mostly twos, later mixed per character as "visual rebellion" ([Creative Bloq](https://creativebloq.com/features/how-into-the-spider-verse-got-its-mind-blowing-look)). The look was built almost entirely in comp. Tools generated halftone dots and hatch lines whose size followed the lighting. "ChromaShifter" used colour offset instead of DOF blur. Rim-light dots were left loose so a swinging character would not appear to be "swimming through a pattern" ([Foundry](https://www.foundry.com/insights/film-tv/graphic-look-in-comp-spiderman)). AI: "comic-book 2D/3D hybrid, halftone dots, offset CMYK misregistration, ink outlines on 3D, cross-hatching, on-twos stepped motion, kinetic text" (P). Code: render clean, then stylise in comp. In Blender, threshold shadow passes into halftone and use Line Art for ink. In HyperFrames, a halftone shader or CSS `radial-gradient` dots, ±2–4 px RGB offset, and twos stepping on the character only (P). Pitfall: AI output is smooth, so step it in post. Never use the franchise name.

### Technique-driven 2D

**Cut-out / puppet.** Look: rigid pieces rotating at pivots, little redrawing (P). Code: SVG/PNG parts with `transform-origin` pivots in GSAP, twos stutter, paper texture (P). AI: "paper cut-out animation, jointed pieces, visible paper texture, stop-motion stutter" (P).

**Rotoscope.** Look: traced live action with drawn surface and visible boil; Fleischer invented the rotoscope (P). Route: AI video-to-video restyle of real footage (Aleph 2, Wan VACE, EbSynth 2), or ffmpeg `edgedetect` plus posterise plus twos stepping plus line boil (P).

**Line boil and pencil test.** Line boil comes from retracing a drawing about three times and cycling the traces; tighter traces wobble less ([PremiumBeat](https://www.premiumbeat.com/blog/how-to-create-line-boil-animations)). Code: an SVG `feTurbulence` + `feDisplacementMap` filter whose seed changes every 2–3 frames at 1.5–3 px, or AE Turbulent Displace with `seed = Math.floor(time*12)` (P). Pencil test adds graphite desaturation, paper, peg holes and twos (P). Pitfall: models "clean up" rough lines, so add the roughness in post.

**Motion comic.** Panels with parallax layers, a camera move per panel, halftone and SFX lettering, kept inside panel borders. Build it entirely in HyperFrames/Remotion from AI or drawn panel art (P).

**Ink-wash (shuimo).** Shanghai Animation Film Studio pioneered it around 1960–61 through laborious layered photography. It was abandoned after the 1990s on cost and revived in *Nobody* (2025) with *liubai* blank space ([Animation Obsessive](https://animationobsessive.substack.com/p/animating-chinese-ink-wash-paintings); [Wikipedia](https://Www.wikipedia.org/wiki/Ink-wash_animation)). AI: "Chinese ink-wash painting animation, wet ink bleed on rice paper, liubai empty space, monochrome with light colour wash" (P). Code: ink-bleed via a noise-grown blurred alpha mask over rice-paper texture (P). Pitfall: it becomes generic "Asian fantasy", so stress the paper and the emptiness.

**Sand, paint-on-glass, silhouette, shadow puppet.** Caroline Leaf's sand (backlit glass, dark silhouettes) and paint-on-glass (slow-drying oils re-photographed after each change) are straight-ahead under-camera methods ([AWN](https://www.awn.com/animationworld/animating-under-camera); [Wikipedia](https://en.wikipedia.org/wiki/Caroline_Leaf)). Reiniger's 1926 *Prince Achmed* is the silhouette reference ([Wikipedia](https://wikipedia.com/wiki/Silhouette_animation)). AI image-to-video is good at the continuous morphing these looks need (P). Prompts (P):
- *Sand:* "sand animation on backlit lightbox, silhouettes, grains morphing".
- *Paint-on-glass:* "paint-on-glass animation, oil paint smears morphing between scenes, backlit".
- *Shadow puppet:* "shadow puppet theatre, jointed leather puppets, perforated patterns, warm backlit screen".

Code: SVG silhouettes with pivot joints and a warm radial backlight, stepped (P).

**Professional and Blender route for all 2D.** Pros draw in TVPaint, Toon Boom Harmony, Clip Studio or Animate, following layout → genga → nigen → douga → paint → compositing ([arXiv survey](https://arxiv.org/html/2501.06250v3)). Blender Grease Pencil keys hold stroke data per frame. Blender Studio's *Cowboi* project built an anime-like NPR workflow entirely in the viewport ([Blender manual](https://docs.blender.org/manual/en/dev/grease_pencil/animation/introduction.html); [Blender Studio](https://studio.blender.org/blog/cowboi/)).

## 3D, stylised CG and stop-motion: render clean, stylise in comp

Since 2018, stylised CG has been defined less by materials than by **cadence plus 2D marks layered on 3D**. Its studio pipelines confirm the "render clean, stylise in comp" approach ([Foundry](https://www.foundry.com/insights/film-tv/graphic-look-in-comp-spiderman)). Stop-motion is defined by held poses (often on twos), tactile imperfection, a locked or motion-control camera and warm practical light ([veo3ai.io](https://www.veo3ai.io/blog/veo-3-stop-motion-video-generator-2026)) (V).

### Feature 3D

**Pixar-inspired feature 3D.** Seedance-oriented guides list the traits as rounded soft-edged characters, large expressive eyes, subtle subsurface skin, soft global illumination and clean studio light ([Seedance blog](https://www.seedance.tv/blog/seedance-2-0-animation-guide)) (V). AI: "stylized 3D animated feature film still, soft global illumination, subsurface scattering skin, large expressive eyes, rounded appealing shapes, shallow depth of field, rim light, warm color script" (P). Route it to Seedance 2.x image-to-video from a Nano Banana or GPT Image still. Seedance is called the most reliable for hands and faces ([Higgsfield](https://higgsfield.ai/blog/ai-video-hands-faces)) (V). Blender: Cycles, skin Subsurface Weight about 0.1–0.3, AgX, DOF, on ones with motion blur, squash-and-stretch rig (P). Pitfall: finger counts. RIFE is fine here.

**DreamWorks-, Illumination- and Disney-3D-inspired.** All three entries are unsourced descriptions (P):
- *DreamWorks-inspired:* angular, snappy, the raised-eyebrow smirk; newer films go painterly.
- *Illumination-inspired:* rubbery capsule shapes, high-key candy palette, slapstick squash.
- *Disney-3D-inspired:* large eyes, lush hair sims, glowing magic particles, Broadway acting.

Prompt the traits, never the studio.

**Puss in Boots-inspired painterly storybook.** The director's "fairy tale painting look". Visual development moved toward brighter colours and harder edges with illustrated-level fur, and the first pass overshot and "lost his iconic look" ([befores & afters](https://beforesandafters.com/2023/01/11/heres-how-dreamworks-lent-a-whole-new-brand-of-stylized-look-and-feel-to-puss-in-boots-the-last-wish)). The SIGGRAPH talk lists edge breakup, graphic rims, textured FX and sharpened cloth folds ([ACM](https://unpaywall.org/10.1145%2F3577023.3585289)). AI: "fairy tale painting style 3D, brush-stroke edges, graphic rim light, simplified painted fur" (P). Blender: Fresnel into a Constant ramp for graphic rims, noise alpha on silhouettes, Grease Pencil FX (P).

**Mitchells-inspired watercolour CG.** The world was built from thousands of real watercolour strokes. Fur used painted squiggles instead of simulated fur. Watercolour textures sat in shadows that move with the characters, and the production had a dedicated inking team ([SIGGRAPH blog](https://blog.siggraph.org/?p=13404); [befores & afters](https://beforesandafters.com/2023/06/28/this-was-the-first-cg-animated-movie-ive-ever-heard-of-that-actually-had-a-dedicated-inking-team/)). Recipe: scanned watercolour alphas multiplied into Shader-to-RGB shadow regions, plus marker-textured Line Art (P).

**Arcane-inspired painterly NPR.** Fortiche builds a 3D set, paints it by projecting matte paintings onto the assets, and keeps lines freehand and "a little shaky" ([80.lv](https://80.lv/articles/arcane-artists-show-how-they-combine-traditional-art-3d-for-backgrounds)). Hand-drawn FX are layered on top (After Effects per RedShark, lower confidence) ([RedShark](https://redsharknews.com/why-netflixs-arcane-looks-so-good-how-fortiche-ramped-up-the-animation-pipeline)). AI: "painterly 3D animation, hand-painted brush stroke textures, oil-painting lighting, 2D hand-drawn effects over 3D, moody teal and amber palette" (P). Blender: UV Project from camera for painted mattes onto proxy geometry, Substance-painted textures ([80.lv Ekko](https://80.lv/articles/3d-artist-recreates-arcane-s-ekko-with-substance-3d-blender)).

**Cel-shaded 3D (Guilty Gear-inspired anime 3D).** In cel shading "the surface is either lit, or not", so every bit of surface noise distracts. Each character has its own lights, and motion is deliberately limited to remove 3D-ness ([Motomura GDC slides](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf); [Polycount](https://polycount.com/discussion/comment/2099538)). Blender's core is Shader to RGB → Color Ramp (Constant) → Emission, which is EEVEE-only; in Cycles it comes out flat ([Blender manual](https://docs.blender.org/manual/en/4.0/render/shader_nodes/converter/shader_to_rgb.html)). Add Line Art or Freestyle outlines, or an inverted-hull Solidify outline, hand-edited face normals, and holds on twos or threes (P). Pitfall: outlines boil and swim in AI output.

### Physical and stop-motion

The cross-cutting AI facts (V) come from [veo3ai.io](https://www.veo3ai.io/blog/veo-3-stop-motion-video-generator-2026):
- Veo understands "stop motion", "claymation" and "frame-by-frame animation" as explicit instructions. Lead with the technique name.
- Use cadence cues ("stepped 12fps stop-motion motion", "animated on twos") and "locked-off camera, no camera movement".
- Avoid "smoothly" and "gliding". Keep actions slow ("slowly waddles"), and regenerate any clip that comes out too smooth.
- Failure modes: motion too smooth, glossy CG materials, camera drift, busy scenes, and character drift between clips.
- Claymation and LEGO-style are the most forgiving. Mixed media is hardest.

For Kling, specify material, character movement and camera behaviour separately ([Sostav](https://www.sostav.ru/blogs/294509/112697)). Universal post (P): step to 12 fps; jitter every held pose ±1–2 px and ±0.2°; add exposure flicker of ±2–4%, light grain and Foley (clay squelch, plastic clicks, paper rustle). Never apply RIFE.

**Claymation (Aardman-inspired).** Look: matte plasticine with thumbprints, wide replacement-mouth grins, a slightly boiling surface, warm tabletop light, macro DOF (P). AI: "claymation, plasticine with visible fingerprints, handmade miniature set, stepped 12fps stop-motion, warm tabletop light, macro lens". Higgsfield options are the Claymotion explainer preset or the Marketing Studio "Claymation Storm" preset (CLI). Blender: Cycles, roughness about 0.6, light SSS, Voronoi/noise fingerprint displacement whose noise offset changes per stepped frame (P). Pitfall: faces morph between shots. Reuse the identical character description word for word ([Opus Clip](https://www.opus.pro/blog/claymation-ai)) (V).

**Laika-inspired puppet.** Replacement faces are 3D-printed and swapped each frame: 64,000 for *Kubo* ([Guinness](https://www.guinnessworldrecords.com/world-records/693110-most-3d-printed-faces-made-for-a-stop-motion-film)) and more than 142,000 for *Wildwood* ([3Dnatives](https://www.3dnatives.com/en/wildwood-3d-printing-02112026/)). AI: "handcrafted stop-motion puppet film, fabric costume texture, miniature set, motion-control camera, moody gothic lighting, tiny imperfections" (P). Blender: shape-key face swaps on Constant interpolation with a faint seam line; smooth camera, stepped puppets (P).

**Felt, paper, brick, toy, object, pixilation, tilt-shift.** All entries are P unless linked:
- *Needle felt.* Fuzzy fibre halos and soft light. Fibres should flicker between frames.
- *Paper / papercraft.* Layered cut paper with real drop shadows and torn edges, on threes (8 fps). AI image-to-video works best in short 3–5 s clips, because long clips "melt" the paper into 3D. Blender: stacked alpha planes plus Solidify.
- *Brickfilm.* Glossy ABS plastic, studs, claw hands, on twos. Never write the brand. Watch for bendy minifig arms.
- *Designer vinyl toy.* Matte vinyl, chibi proportions, infinite-cove studio. Higgsfield has "Toy 3D Render" and "Chrome Toy Render" presets.
- *Object animation.* Tabletop, top-down, on twos.
- *Pixilation.* Generate normal live action, then frame-step to 6–12 fps with position jumps.
- *Tilt-shift miniature.* High angle, then a gradient-masked blur band plus 20–30% saturation in post. Prompted tilt-shift often works on its own.

### Technical and graphic 3D

**PS1 / retro 3D.** Look: vertex jitter, affine texture warping, posterised low-res textures, Gouraud light, 15-bit colour with Bayer dither, 320×240 nearest-neighbour upscale ([3D AI Studio](https://www.3daistudio.com/blog/ps1-graphics-how-to-make-ps1-style-3d-models)). Blender add-ons: free PSX Retro Tools, paid Drips PSX Efx, PSX Cycles for Blender 4.2+ and 5.0 ([Fawkek](https://fawkek.itch.io/psx-retro-tools); [PSX Cycles](https://superhivemarket.com/products/psx-cycles?search_id=51000196)). Post fake: downscale with `-sws_flags neighbor`, `palettegen`/`paletteuse` with Bayer dither, upscale nearest-neighbour (P). AI route: image-to-video from a PS1 still, with jitter and dither added in post (P).

**Low-poly, voxel, isometric.** Recipes (P):
- *Low-poly.* Decimate (planar) modifier with flat shading.
- *Voxel.* Remesh in Blocks mode, or geometry nodes Volume to Points → Instance Cube.
- *Isometric.* Orthographic camera at X 54.736°, Z 45°.

Higgsfield explainer presets include Low Poly, Isometric Flat Vector and Pixel Art (CLI).

**Unreal-realtime cinematic, product, soft-body, cloth/fluid sims, geometry-nodes loops.** These are models' native "realistic CG" comfort zone, so route them to Kling or Veo (P). Keywords and Blender routes (P):
- *Realtime cinematic.* "volumetric lighting, game trailer".
- *Product.* "seamless studio backdrop, softbox reflections, slow orbit, exploded view, macro".
- *Soft-body.* "inflatable glossy balloon 3D, jelly wobble". Blender: Cloth with Pressure.
- *Cloth / fluid.* Blender: Mantaflow FLIP.
- *Geometry-nodes loops.* Instance on Points driven by a periodic Scene Time sine.

**Memoji-like and battle-royale-like characters.** Memoji-like: "glossy 3D emoji avatar, big head, smooth plastic skin, white background". Battle-royale-like: "stylized game character, chunky proportions, saturated outfit, bright sky" (P).

## Art media, print and internet aesthetics: imitate the physical rule

Art-medium looks convince when you copy the medium's physical constraints (palette limit, edge quality, misregistration, paper) and its cadence. A style label alone does not do it. Historical techniques give concrete rules to imitate.

**Oil paint (Loving Vincent-inspired).** Actors were shot against green screen. About 125 artists then painted roughly 65,000 oil frames over the footage, each a painting photographed and then painted over, at 12 fps ([Smithsonian](https://www.smithsonianmag.com/arts-culture/how-creators-loving-vincent-brought-first-fully-painted-animated-film-to-life-180968210/); [Hollywood Reporter](https://www.hollywoodreporter.com/behind-screen/how-loving-vincent-created-animated-film-van-goghs-iconic-style-1067364)). Sources disagree on headcount: a SIGGRAPH abstract says more than 50 painters. AI: "thick impasto oil paint, visible directional brushstrokes following form, saturated complementary colours" (P). Best route: restyle your own live footage with EbSynth 2 from a painted keyframe, or with Aleph 2 or Wan VACE. Keep 12 fps holds and let strokes vary between holds instead of optical-flow smoothing. Do not name the painter.

**Watercolour, gouache, charcoal, sumi-e.** Keywords and post (all P):
- *Watercolour.* "transparent wash, wet-on-wet blooms, pigment granulation, hard dried edges, white paper showing through". Post: paper multiply, 12 fps holds, no heavy sharpening.
- *Gouache.* "matte opaque, flat layered colour, chalky finish, dry-brush edges".
- *Charcoal.* "charcoal on toned paper, smudged shading, construction lines, eraser marks". Post: 8–12 fps with line jitter.
- *Sumi-e.* "sumi ink wash on rice paper, single expressive strokes, ink bleed, vast negative space, red seal accent".

Higgsfield's Watercolor Chronicle and Hand Drawn explainer presets cover two of these (CLI).

**Printmaking: risograph, linocut/woodcut, ukiyo-e, halftone/pop.** Keywords:
- *Risograph:* 2–3 inks, halftone dots, grainy paper, ink speckles, slight misregistration ([Filmora](https://filmora.wondershare.com/ai-prompt/ai-risograph-style-prompts.html)) (V).
- *Linocut/woodcut:* "woodcut print, linocut, hand-carved, bold black and white, relief print" ([gptprompts.ai](https://gptprompts.ai/ai-image-styles/woodcut)).
- *Ukiyo-e:* a recognised style tag for flat Edo woodblock compositions ([NovelAI docs](https://docs.novelai.net/en/image/tutorial-artstyles)).
- *Pop:* Ben-Day dots, bold primaries.

Post (P): threshold to 1-bit, carved-grain overlay, 1–2 spot colours, a few pixels of channel offset. Higgsfield Marketing Studio has Risograph Misregistration, Ukiyo-e Paper Waves, Screen-Print Poster, Folk Linocut Stickers and Zine Halftone presets (CLI).

**Collage / cut-paper (Gilliam-inspired).** 2D stop-motion from found imagery (Victorian engravings, postcards). Jaws are separated to fake speech, and cut edges are blackened so they pop. Gilliam chose it as "the quickest, easiest form of animation" ([Pixartprinting](https://www.pixartprinting.co.uk/blog/terry-gilliams-unusual-animated-collages/); [Open Culture](https://www.openculture.com/2020/11/terry-gilliam-reveals-the-secrets-of-monty-python-animations-a-1974-how-to-guide.html)). This is the strongest code-native look. Use public-domain engravings plus cut-outs, pivot jaws in GSAP, dark edges, paper shadows, and step to 8–12 fps (P). Higgsfield has Cut-Paste Collage, Halftone Street Collage and Torn Poster Reveal (CLI).

**Direct-on-film (McLaren-inspired).** McLaren painted and scratched directly onto film stock, including the soundtrack area (drawn sound). *Blinkity Blank* (1955) is almost entirely scratched ([Wikipedia](https://en.wikipedia.org/wiki/Norman_McLaren); [NFB](https://nfb.ca/subjects/film-and-video-arts/norman-mclaren-animation-techniques)). Code: audio-reactive scratches and dots regenerated per frame on black with film-gate jitter (P). Prefer code to AI here.

**Pixel art, ASCII, stained glass, Art Deco, psychedelic, chalk/whiteboard, light painting, projection mapping.** Recipes (all P):
- *Pixel art.* Nearest-neighbour downscale, quantise to 16–32 colours, step to 8–12 fps, integer upscale. Never use AI upscalers or RIFE, which blur pixels. Higgsfield `autosprite` makes game sprite sheets (idle/walk/run/attack, 25 frames at 256 px) (CLI).
- *ASCII.* Render in code via luminance-to-glyph mapping, not AI.
- *Stained glass.* "thick black lead lines, jewel-tone translucent glass, backlit glow".
- *Art Deco.* "geometric symmetry, sunburst motifs, gold and black, stepped architecture".
- *Psychedelic.* "melting typography, op-art moiré, liquid light show", with hue cycling.
- *Chalk or whiteboard doodles.* Line boil plus write-on reveals. Higgsfield has a Whiteboard Doodle preset (CLI).
- *Light painting.* Additive blending plus temporal echo trails.
- *Projection mapping.* Hard-edged graphics aligned to architecture at night.

**Internet aesthetics.** Definitions:
- *Vaporwave:* palms, dolphins, checkerboards, Greek statues, early CG, VHS scanlines, faded pastels ([Adobe Express](https://www.adobe.com/uk/express/learn/blog/what-is-vaporwave)).
- *Synthwave:* more cinematic and sleek. *Y2K / Frutiger Aero:* gloss, transparency, CGI nature plus tech ([Adobe blog](https://blog.adobe.com/en/publish/2021/05/25/explore-the-lighthearted-retro-futurism-of-vintage-vaporwave-design)).
- *Liminal spaces:* empty transitional places that feel eerie ([The Collector](https://www.thecollector.com/vaporwave-art-retro-tech-mall-culture/)).
- *Dreamcore:* no reliable published definition exists.

Higgsfield Soul 2.0 includes Frutiger aero, Y2K studio and Y2K street styles (CLI).

**Morphing dream animation (Deforum-like) and music visualisers.** Deforum's `strength_schedule` sets how much of the previous frame carries forward (default `0:(0.65)`, noise `0:(0.065)`) using `frame:(value)` keyframe syntax ([Deforum wiki](https://github.com/deforum-art/deforum-for-automatic1111-webui/wiki/Animation-Settings)). Parseq schedules seed, strength and prompt weights for beat-synced morphs ([sd-parseq](https://github.com/rewbs/sd-parseq)). For crisp graphics, pre-analyse audio to per-frame FFT JSON and drive HyperFrames or Remotion from it (`useAudioData` / `visualizeAudio`). Never use a live AnalyserNode during render (P).

## Photoreal, camera language and VFX: one move per shot, physics over adjectives

**Realism comes from physics, not adjectives.** "Cinematic", "realistic" and "high quality" give the model nothing to act on. Name a light source and direction ("low golden morning sun through the window is the only light"), and describe weight ("small wrist corrections keep it level") ([Higgsfield](https://higgsfield.ai/blog/ai-video-look-real-2026)) (V). The same source gives lens specs that work:
- portrait tele: 29° FOV at about 4 m
- wide: 84° at 1.2–1.5 m
- standard: 47° locked for the shot
- anamorphic: oval bokeh plus horizontal flare

It also gives imperfection cues: "a breathing tripod frame", handheld with "footstep pulse… never gimbal-smooth", open shadows, halation, visible pores, Kodak Vision3 250D/500T stock emulation. Classic AI tells are weightless motion, glossy skin, warped hands, floating objects, impossible camera paths and broken shadows ([Renderforest](https://www.renderforest.com/blog/make-ai-videos-look-realistic)).

**Post chain.** Upscale → correct → LUT at 50–70% → animated 35 mm grain at 8–15% → light blur ([invideo](https://invideo.io/blog/luts-film-grain-ai-video/)). Grain must be animated, because static grain looks wrong ([Vindral](https://composer.docs.vindral.com/docs/film-grain)). The invideo UGC advice (30–40% Soft Light grain) conflicts with its own film figure, so test it. Keep the grade neutral or cool (user rule: no yellow tint). Add grain after upscale at output resolution.

**Period and format looks.** Pairings (P except the Super 8 frame rate):

| Look | Prompt | Post |
|---|---|---|
| 16 mm | "shot on 16mm film, Kodak Vision3 500T, visible grain, soft halation, slight gate weave" | Coarser grain, gate weave via `crop=x='2*sin(n/3)'` |
| Super 8 | "Super 8 home movie, warm faded colour, light leaks" | Conform to 18 fps, which silent Super 8 typically ran at ([Creative COW](https://creativecow.net/?p=620833)); heavy grain, rounded gate |
| VHS | "1990s VHS camcorder footage, date stamp, tape noise" | `scale=360:-2,scale=1080:-2:flags=neighbor,rgbashift=rh=4:bh=-4,noise=alls=25:allf=t,eq=saturation=1.3` plus scanlines |
| iPhone UGC | Luma's S.C.E.N.E. framework: "Shot on iPhone, slight handheld shake, 9:16… Avoid: studio lighting, perfect composition" ([Luma](https://lumalabs.ai/news/ugc-style-ai-video-prompts)) | Light sharpening, phone room tone |

The ffmpeg filters themselves (`noise` with `allf=t`, `curves=vintage`, `vignette`, `rgbashift`) are documented ([ffmpeg-filters](https://man.archlinux.org/man/ffmpeg-filters.1.en)). The combined strings are not tested.

**Camera vocabulary models recognise.** Google lists:
- *Angles:* eye-level, low, high, bird's-eye, worm's-eye, Dutch, OTS, POV.
- *Moves:* static, pan, tilt, dolly, truck, pedestal, zoom, crane, aerial, handheld, whip pan, arc.
- *Optics:* wide-angle, telephoto, shallow or deep DOF, lens flare, rack focus, fisheye, dolly zoom.
- *Edit terms:* match cut, jump cut, split diopter.
- *Pacing:* slow motion, time-lapse.

Google warns that some advanced terms are "not officially supported" ([Google Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)).

**Model-specific camera rules:**
- *Seedance:* ONE camera move per shot, because combining push, pull and pan raises instability. Favour slow continuous motion over sprints. Do not force exact timecodes. Use `()` for music, `<>` for SFX, `{}` for dialogue and `[]` for subtitles ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md)). Luma contradicts the timecode rule and suggests timecoded prompts for 10–15 s clips ([Luma](https://lumalabs.ai/learning-center/articles/how-to-prompt-seedance-2.0)).
- *Kling:* defaults to static framing without camera direction ([imagine.art](https://www.imagine.art/blogs/kling-3-0-prompt-guide)). "Push-in on her face as she turns" beats "cinematic camera movement" ([Kling](https://kling.ai/blog/kling-ai-camera-control-video-guide)).

**Camera moves as recipes.** For each move, the AI route is a Higgsfield tile or prompt wording. Code fallbacks are P:

| Move (use) | AI route | Code / traditional fallback |
|---|---|---|
| Dolly in/out (focus, reveal) | "slow push-in on…", Higgsfield Dolly In/Out | Keyframed crop on a 4K plate, ≤1.35x per user rule |
| Crash / rapid zoom (reactions, hooks) | Crash Zoom tile, "fast crash zoom onto her face" | GSAP `expoScale` scale 1→2 in 4–6 frames plus a blur frame |
| Dolly zoom / vertigo (realisation) | Dolly Zoom tile, "vertigo effect" (Veo vocabulary) | Scale foreground matte up while the background plate scales down |
| Orbit / Lazy Susan / 360 (product, hero) | 360 Orbit, Lazy Susan, Hero Cam tiles | Blender turntable; or 2.5D depth-map parallax |
| Crane / jib / aerial pullback (scale) | Crane Up/Down, Aerial Pullback | Blender greybox camera rendered as a white-model reference for Seedance 2.5 / Kling 4.0 |
| Whip pan (transition) | Whip Pan tile | translateX ±120% in 4–8 frames, directional blur, whoosh |
| FPV drone / fly-through / road rush (energy) | FPV Drone, Flying Cam Transition, Road Rush | Blender path camera through a scene |
| Handheld / wiggle / snorricam (UGC, panic) | Handheld, Wiggle, Snorricam | Noise-driven position/rotation stepped per frame |
| Bullet time (frozen action) | Bullet Time tile, viral preset, Cinema Studio speed ramp | 2.5D parallax of one matted frame |
| Rack focus / low shutter / hyperlapse / timelapse | Focus Change, Low Shutter, Hyperlapse, Timelapse tiles | Animated blur masks; frame-blend echo for low shutter |
| Through object, eyes in, mouth in (surreal transitions) | Through Object In/Out, Eyes In, Mouth In | Zoom-through mask transition into a dark region |

For exact repeatable paths, use the white-box route. Block the move in Blender, render a grey or depth pass, and feed it as a reference video. Seedance 2.5 accepts 3D white-model blockouts and green-screen plates ([CineD](https://www.cined.com/bytedance-seedance-2-5-api-goes-live-30-second-single-shot-clips-50-reference-inputs-and-3d-camera-blockouts/)). Kling 4.0 Omni accepts white-model and depth-map videos ([The Decoder](https://the-decoder.com/kling-ai-drops-version-4-0-with-stereo-audio-multilingual-lip-sync-and-a-lighter-flash-variant/)).

**VFX: AI for chaos, compositing for precision.** Effects with no "correct" geometry (energy, churning water, smoke, haze) suit generative models. Close, character-driven or physically precise shots suit CGI, practical or compositing work ([invideo](https://invideo.io/blog/ai-vfx/)). For a custom effect in Seedance, attach a reference VIDEO of the effect, because text descriptions of effects "may not follow logic" ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md)). Runway Aleph 2.0 and Luma Ray3 Modify relight, change weather or season, and swap elements on existing footage while keeping the motion ([Scenario](https://help.scenario.com/en/articles/runway-aleph-the-essentials/); [Luma](https://lumalabs.ai/news/ray3-modify)). That makes them the first stop for sky, rain, snow and relighting on the user's own room footage, consistent with the "keep the real room" rule. AI rotoscoping chatters on whip pans and flyaway hair, so green screen still wins for hero shots ([invideo](https://invideo.io/blog/ai-rotoscoping/)). Matte tools include ONYX AI Matte 2.5 (SAM 3 + VitMatte) ([CG Channel](https://www.cgchannel.com/2026/03/onyx-ai-matte-automatically-generates-masks-from-video-footage/)) and Higgsfield `sam_3_video` / `video_background_remover` (CLI).

Effect-by-effect map. The Higgsfield template names are from its library. The compositing fallbacks are P and untested:

| Effect | AI route | Compositing fallback |
|---|---|---|
| Explosion / fire / sparks | Higgsfield Explosion, Building Explosion, Set on Fire; or generate the element "on pure black background" | Screen/Add blend of the element, light wrap, plate flicker |
| Disintegration / dust | Higgsfield Disintegration (also mixable via Effects Mix ([Higgsfield](https://higgsfield.ai/blog/Higgsfield-Effects-Mix-Lets-You-Tell-Bigger-Stories))) | SAM matte → Blender/AE particle emitter, noise-gradient matte wipe |
| Melt / liquid / transformation | Melting, Turning Metal, Diamond, Werewolf; or start/end-frame keyframes (Veo, Kling) | Displacement + turbulence + dissolve; RIFE morph between two frames |
| Shatter | — | Blender Cell Fracture on a frame-textured plane; HyperFrames `glass-shard-title` block |
| Levitation / flight | Levitation, I Can Fly, Hero Flight | Clean plate + mask out the support; Aleph object removal |
| Clones | Clones, Infinite Clones, Clone Explosion | Locked camera, multiple takes, split-screen masks (more reliable than AI) |
| X-ray / wireframe / point cloud / lidar | X-Ray, Wireframe, Point Cloud, Lidar transition | Inside the matte: `edgedetect` + `negate`, cyan tint, scanlines |
| Portal / energy / hologram / lightning | Portal, Thunder God, Innerlight | Procedural additive glow / fresnel scanlines in AE, HyperFrames or Blender, tracked to the plate |
| Elements / powers | Fire, Water, Earth, Air Element; Freezing; Northern Lights | Stock elements in screen mode with depth layers |
| Weather / relight / sky | Aleph 2.0, Ray3 Modify | Sky luma key + SAM, stock sky, matched grade |
| Time freeze / rewind / speed ramp | Stop World, Frozen in Motion; Cinema Studio 3.0 ramps (Flash In/Out, Slow-mo, Impact, Ramp Up) | `reverse`/`areverse`; `setpts` segments; prompt "high-speed 1000fps camera" for true slow-mo |
| Face / character swap | Kling 4.0 Creative Recreation, Higgsfield Recast / Character Swap | Consent and platform policy apply |
| Datamosh / glitch | Higgsfield Glitch template (cosmetic only) | Real P-frame datamosh offline in ffmpeg/Avidemux; models can't do it reliably |

## Motion graphics in code: deterministic, exact, and the place for type

Code should own anything that must be exact: typography, UI, data, logos and frame-exact beat sync. AI owns organic plates such as liquids, smoke, fabric, b-roll and character performance. The hybrid is AI plate → cut-out and upscale → code graphics on top (P). That matches the user's rejection of flat code-only reels on 2026-12-15.

**Tooling facts.** GSAP is now "100% free for all users", including SplitText, ScrambleText, MorphSVG, DrawSVG, MotionPath, Physics2D and Inertia ([GSAP pricing](https://gsap.com/pricing/)). Its core eases are power1–4, back, bounce, circ, elastic, expo, sine and steps. EasePack adds rough, slow and expoScale (perceptually even zooms). Separate plugins are CustomEase, CustomBounce and CustomWiggle ([GSAP Eases](https://gsap.com/docs/v3/Eases/)). The canonical masked line reveal is SplitText `mask:"lines"` with `gsap.from(self.lines,{yPercent:110, opacity:0, duration:0.8, ease:"power3.out", stagger:0.08})` after `document.fonts.ready` ([GSAP SplitText](https://gsap.com/docs/v3/Plugins/SplitText/)).

On the Remotion side:
- `spring()` defaults to mass 1, damping 10, stiffness 100 ([Remotion](https://www.remotion.dev/docs/spring)).
- `@remotion/transitions` offers fade, slide, wipe, flip, clockWipe, iris and cube (cube is paid) ([Remotion](https://www.remotion.dev/docs/transitions/presentations)).
- Three.js must be driven by `useCurrentFrame()` with the ANGLE renderer ([Remotion Three](https://www.remotion.dev/docs/three)).
- gl-transitions publishes a GLSL catalogue that includes page-curl and morphs ([gl-transitions](https://unpkg.com/gl-transitions@1.76.1/skills/gl-transitions/references/catalog.md)).

**Seek-safety is the hidden constraint.** HyperFrames renders by seeking each frame and screenshotting it ([HeyGen research](https://www.heygen.com/research/html-to-video)). It forbids `Date.now()`, `requestAnimationFrame`, timers, unseeded randomness and mid-render loading. `Math.random` is reseeded per seek, but values resolved lazily on a tween's first render can still vary across workers ([HyperFrames determinism](https://hyperframes.heygen.com/concepts/determinism)). GSAP timelines must be built paused and synchronously ([DEV](https://dev.to/kyisaiah47/seek-safe-animation-one-paused-timeline-scrubbed-4jmp)).

Seek status by technique (P):
- **Safe:** all kinetic type except scramble, mask reveals, draw-on, morph, count-ups, charts, CSS 3D, parallax, stepping, closed-form springs, pre-baked audio.
- **Needs care:** scramble, glitch, particles (use analytic positions, i.e. a pure function of t), Physics2D/Inertia (bake them), WebGL (`uTime` from the seek), map tiles, infinite repeats.

The recipe catalogue that follows is practitioner starting values (P). Easing grammar: ease-out for entrances, ease-in for exits, inOut for moves, linear only for drift. Overshoot reads playful, elastic cartoony, expo premium/tech. Durations: micro 150–300 ms, UI 300–600 ms, scene moves 600–1200 ms, camera drifts 3–8 s.

| Technique | GSAP / HyperFrames recipe | Remotion / other | AE equivalent | AI role |
|---|---|---|---|---|
| Word-pop captions | `from(words,{scale:0.6,opacity:0,y:20,duration:0.25,ease:"back.out(2.5)"})` at each whisper timestamp | `spring` damping 12, stiffness 200 | Text animator scale range | none |
| Typewriter + caret | SplitText chars, stagger 0.03–0.05; caret `steps(1)` from time | `text.slice(0, n(frame))` | Typewriter preset | none |
| Split stagger / mask reveal | yPercent 100–110, 0.6–0.9 s, power3/expo.out, stagger 0.02–0.04 chars / 0.06–0.1 lines | `clip-path: inset()` | Range selector / track matte | none |
| Scramble / decode | ScrambleText, 0.8–1.2 s, seeded | PRNG keyed by frame+index | Character Offset | none |
| Variable-font morph | tween `--wght` 100→900, 0.6–1.2 s power2.inOut | interpolate the axis | Variable fonts (version-dependent) | none |
| 3D type | CSS perspective per char; Three.js TextGeometry | `<ThreeCanvas>` | C4D / Element 3D | AI plates behind |
| Shape morph / draw-on | MorphSVG 0.6–1 s; DrawSVG 0.8–1.5 s | `@remotion/paths` | Trim Paths | none |
| Liquid blob | SVG goo filter (blur ≈10 + alpha matrix `18 -7`) or seeded noise path | metaball shader | Turbulent Displace | AI for real liquid |
| 2.5D parallax | layers at depth factors 1.0/0.5/0.2, 4–8 s sine.inOut push | same | 3D layers + camera | AI layered plates cut out |
| Isometric explainer | iso transform, drop-ins `bounce.out` / `back.out(1.7)`, stagger 0.05–0.1 | same | Duik / iso presets | Higgsfield Isometric Flat Vector |
| Flat vector explainer (Kurzgesagt-inspired) | SVG plus `sin(t)` idle breathing | Lottie rigs | Duik / RubberHose → Bodymovin | illustration plates only |
| Screen-Studio-style zoom | 1→1.8–2.2x over 0.6–0.9 s, origin = cursor, hold ≥1 s | interpolate scale + translate | null camera | none (user rule: no zoom during demos) |
| Cursor choreography | MotionPath bezier 0.5–0.9 s, click scale 1→0.85→1 + ripple | same | — | none |
| Count-ups / charts / maps | `{v}` tween 1–2 s expo.out, tabular nums; bars `scaleY` stagger 0.05–0.08; D3 for paths only; pre-cache tiles | `interpolate` with clamp | Slider expressions / GEOlayers | none |
| Logo sting | strokes draw on → fills → wordmark → `back.out(1.4)` settle, 2–4 s with sound hit | spring damping 12–14 | Trim Paths + Overshoot → Lottie | AI backgrounds |
| Transitions | wipe, iris, zoom-through, whip (4–8 f), glitch (3–6 f), light leak (10–20 f), cube/flip, shared-element morph | `@remotion/transitions`, gl-transitions | CC Page Turn, etc. | Higgsfield Transitions app, Seamless/Portal/Melt templates |
| Glitch / VHS / CRT | seeded RGB-split slices ±2–8 px; scanline gradient 2–3 px | shader | Datamosh 2 | none |
| Halftone / dither / ASCII | luminance shader | p5.js port | Color Halftone | none |
| Grain / paper | looping grain at 6–15% overlay; seeded texture offset | same | Add Grain | none |
| Particles / generative | analytic `p0 + v·t + ½g·t²` + noise(t) | seeded p5 | Particular | AI for organic smoke |
| Motion blur | blur ∝ velocity; smear scaleX 1.3 for 1–2 frames; sub-frame averaging | `@remotion/motion-blur` (API unverified) | RSMB | — |
| Neo-brutalist / Swiss / Apple-keynote | thick borders + `6px 6px 0 #000` shadows, `back.out(3)` press; grid + hard cuts; 5–8 s sine push, masked lines | same | — | product plates |
| 3D card carousel | `rotateY(i·360/n) translateZ(R)` ring | R3F | — | registry `cuboid-carousel` |

Screen Studio's auto-zoom zooms toward the cursor just before a click ([Screen Studio](https://www.screen.studio/guide/animations)). Its spring parameters are undocumented.

**2026 trends.** Roundups converge on a backlash against AI sameness: hand-drawn and frame-by-frame looks, analog grain and paper, torn-paper collage with choppier frame rates, editorial modular layouts, hybrid 2D/3D, glass and dispersion shapes, and AI used only for parts of a piece ([Videobolt](https://blog.videobolt.net/post/top-motion-graphics-trends-2026); [Designity](https://designity.com/blog/2d-animation-trends-2026)). These are vendor blogs with no usage data.

## Higgsfield catalogue: four preset systems, and the CLI sees only part

Higgsfield's style and motion options live in separate systems that are triggered differently. The CLI was inspected read-only on 2026-12-16; no credits were spent. **None of the web template libraries is exposed through `higgsfield preset list`.**

**Web Camera Controls (about 65 moves, web-only).** They run on DoP ("Higgsfield Standard"), produce 3 or 5 s image-to-video clips, and cost about 3/5/7 credits per 3 s at 720p for Lite/Turbo/Standard ([aliteq](https://aliteq.com/higgsfield-camera-moves.md)). The moves by group:
- *Push/pull:* Dolly In/Out/Left/Right, Super Dolly, Double Dolly.
- *Zooms:* Zoom, Crash Zoom, Rapid Zoom, Dolly Zoom, YoYo Zoom, Eyes In, Mouth In, Eating Zoom.
- *Vertical:* Crane Up/Down/Over The Head, Jib, Tilt, Aerial Pullback, Overhead.
- *Around:* Arc, 360 Orbit, Lazy Susan, 3D Rotation, Bullet Time, Hero Cam, Glam.
- *Lateral and fast:* Pan, Whip Pan, Flying Cam Transition, FPV Drone, Road Rush, Car Chasing, Car Grip.
- *Rigs:* Handheld, Wiggle, Snorricam, Head Tracking, Robo Arm, Object POV, Through Object In/Out.
- *Look and time:* Static, Dutch Angle, Incline, Fisheye, Focus Change, Low Shutter, Hyperlapse, Timelapse (Human/Landscape/Glam), Buckle Up, BTS.

Counts conflict: 65, 66 and "50+". The April 2025 launch cited "80+ motion styles" ([Higgsfield blog](https://higgsfield.ai/blog/61UhiQpNLVrX41WA7QGFdc)).

**Web Motion/VFX library (100 rendered; the page claims "400+").** Groups:
- *Explosions:* Explosion, Building/Head/Clone/Plasma Explosion, Atomic, Disintegration, Face Punch.
- *Elements:* Fire, Water, Earth and Air Element; Thunder God; Freezing; Northern Lights; Money Rain; Sakura Petals.
- *Transformations:* Turning Metal, Diamond, Cyborg, Werewolf, Polygon, Wireframe, Point Cloud, X-Ray, Glitch, Shadow Smoke.
- *Flight:* Levitation, I Can Fly, Hero Flight, Super Fast Run.
- *Transitions:* Roll, Flame, Hole, Melt, Portal, Multiverse, Smoke, Splash, Seamless, Column Wipe.
- *Scenes:* Earth Zoom Out, Aquarium, Duplicate, 3D Rotation.

Source: [higgsfield.ai/motion](https://higgsfield.ai/motion). "Effects Mix" combines two presets ([Higgsfield](https://higgsfield.ai/blog/Higgsfield-Effects-Mix-Lets-You-Tell-Bigger-Stories)). Most date from 2025 DoP-era launches, so their quality may lag Seedance 2.5 and Kling 4.0. That is an unverified inference.

**Viral Presets (45 one-tap templates, no prompt needed).** Examples: Bullet time, Earth zoom, Clones, Infinite clones, Melting, Vanish, Moonwalk, Stop world, Frozen in motion, World morphing, Lidar transition, Comic, Scrapbook collage, Cutout, Canvas, Fallen angel ([higgsfield.ai/effects](https://higgsfield.ai/effects)). Some are split-screen "painting below, animation above" gags ([miracamp](https://www.miracamp.com/learn/video-editing/new-higgsfield-viral-presets)). **Apps** add Angles 2.0, Shots (9 shots from one image), Transitions, Relight, Recast, Video Face Swap, Video Background Remover, Urban Cuts (beat-synced), Japanese Show, Game Dump (12 game styles) and Plushies ([higgsfield.ai/apps](https://higgsfield.ai/apps)).

**Cinema Studio (CLI workflows; camera movement comes from the prompt).**

*Version 4.0* (`cinematic_studio_video_4_0`) exposes:
- camera body: Modern, 35mm, 8mm, DV Camcorder
- lens: Clean Sharp, Anamorphic, Vintage Anamorphic, Warm Vintage, Halation Vintage
- aperture: f/1.4, f/4, f/11
- era: 60s to 2020s
- genre: Action, Epic, Drama, Comedy, Horror, Noir
- tempo: Chaotic, Dynamic, Calm, Single Shot
- light: Silhouette, Practicals, Window, Overhead Fall, Contre-jour, Soft Cross
- colour palettes: 45–50+
- an `@character emotion` wheel

Limits are 30 s, 1080p and 50 references, with `start_image` only in `omni_reference` mode ([Higgsfield](https://higgsfield.ai/blog/cinema-studio-4); CLI). It has no camera-movement parameter. The launch date conflicts (Aug 12 vs a PR dated Oct 28, 2026).

*Version 3.5* has named enums:
- `camera_style`: classic_static, one_take, epic_scale, intimate_observer, impossible_camera, documentary_snap, raw_chaos, dreamy_flow, silent_machine
- `color_grading`: naturalistic_clean, bleached_warm, hyper_neon, teal_orange_epic, sodium_decay, cold_steel, bleach_bypass, classic_bw
- `light_scheme`

These axes are mutually exclusive with `style_prompt` (CLI).

**CLI-exposed presets (the programmable styles).** These are what an agent can actually call:

| Preset family | Count | Examples | How to call |
|---|---|---|---|
| `video-explainer` | 22 art styles | Editorial Motion Graphics, Stickman Cartoon, Watercolor Chronicle, Fairy Tale & Myth, Paper Diorama, Pastel Flat 2D, Colorful 3D, Hand Drawn, Poster Vector, Mannequin, Whiteboard Doodle, 3D Papercraft, Mixed Media, Low Poly, 2D Illustrator, Pixel Art, Claymotion, Isometric Flat Vector, 3D Mix, Studio 3D, Fluffy Toy, Paper collage | `higgsfield preset resolve video-explainer <id>` |
| `soul-v2` | 33 photographic looks | Retro BW, Disposable camera, 80s horror, Double exposure, Frutiger aero, Surreal solarization, Muted cool film | `--style_id` on `text2image_soul_v2`; not combinable with an image reference |
| `marketing-studio-v2` → hypermotion | 82 | Claymation Storm, Ukiyo-e Paper Waves, Anime Cel Storyboard, Stop-Motion Color Cycle, Exploded View Loop, Liquid Gold, Y2K Hologram Fill, Whip-Pan Quartet | `higgsfield preset list marketing-studio-v2 --type <t>`, then the `marketing_studio_v2_video` workflow with `preset_id` |
| → 2d_motion | 42 | Paper Cut Shadow Theatre, Risograph Misregistration, Split Flap Scoreboard, Storybook Page Turns, Pop Art Comic Panels | same |
| → mixed_media | 65 | Needle-Felt Stop-Motion, Plasticine Lettering Poster, Chrome Toy Render, 3D Fur, Torn Poster Reveal, 90s Bedroom CRT | same |
| → saas_motion | 42 | Chalk Blueprint, Isometric Card Flight, Flip Board, Liquid Blob, Aurora SaaS | same |
| → ugc_v2 | 25 | Before and After, Unboxing ASMR, Product Crash, Giant Figure | same |
| `animation-action` | 20+ pages | Meshy biped rig clips (Idle, Walk, Fight, Jump) | used with `3d_rigging` / `meshy_multi_animation` on 3D models, not 2D video |

Other animation tools found in the CLI:
- `kling3_0_motion_control`: one character image plus one driving video.
- `hf_mult_motion_control` / `hf_mult_replace_object` ("Genjutsu"): motion transfer and object swap.
- `draw_to_video`: sketch-on-frame edit.
- `autosprite`: game sprite sheets.
- `3d_jutsu_angles`: novel angles.
- `intone`: character + location + audio → performance.
- Finishing tools: `fps_boost`, `video_upscale`, `topaz_video`, `video_deflicker`, `depth_anything_video`, `sam_3_video`.

**There is no Sakuga, Ghibli or Pixar preset ID** in the 2026 CLI. The 2025 web style presets (Ghibli, Pixar, Simpsons, LEGO and others, built on OpenAI image generation) may be renamed or gone ([Higgsfield blog](https://higgsfield.ai/blog/61UhiQpNLVrX41WA7QGFdc)). The anime page offers shonen, shojo, chibi, retro, painterly and cel-shaded as *prompt* styles, plus Video to Anime (an edit that keeps motion) ([Higgsfield](https://higgsfield.ai/ai-anime-video-generator)).

Mode gotchas (CLI):
- Seedance 2.5 `t2v` takes no media, so start/end frames need `omni_reference`.
- Kling Motion Control needs exactly one image and one video.
- Veo 3.1 runs only 4/6/8 s at 16:9 or 9:16.
- Seedance 2.5 caps at 1080p; use Seedance 2.0 for native 4K.

Real people, trademarks and studio characters return `ip_detected` or `nsfw`.

## Model routing: which engine for which look

Model churn is heavy. Kling went from 3.0 to 4.0 in October 2026 and Seedance from 2.0 to 2.5 in July. Sora 2's web app is gone and its API ended 2026-09-24. Veo 4 is unreleased ([Techsy](https://techsy.io/en/blog/best-ai-video-models); [wavespeed](https://wavespeed.ai/blog/ja/posts/veo-4-alternatives-2026/)). Sora 2 is also absent from Higgsfield's CLI list. The model facts:

- **Veo 3.1:** safest all-rounder (audio, adherence, 4K) in 4/6/8 s clips ([aimlapi](https://aimlapi.com/blog/best-ai-video-generators)) (V).
- **Seedance 2.0:** leads Artificial Analysis image-to-video blind votes ([Techsy](https://techsy.io/en/blog/best-ai-video-models)). **Seedance 2.5:** 30 s single pass, up to 50 references and 3D blockouts ([CineD](https://www.cined.com/bytedance-seedance-2-5-api-goes-live-30-second-single-shot-clips-50-reference-inputs-and-3d-camera-blockouts/)). Its resolution ceiling is disputed.
- **Kling 4.0:** 30 s clips, stereo audio, lip-sync in 10+ languages, 10 keyframes, Omni Reference with 15 assets, and Creative Recreation. It "matched but did not surpass" Wan 3.0 and Seedance 2.5 ([The Decoder](https://the-decoder.com/kling-ai-drops-version-4-0-with-stereo-audio-multilingual-lip-sync-and-a-lighter-flash-variant/)).
- **Kling 3.0:** keeps consistency on photoreal input but drifts in style on non-photoreal input ([Reallusion](https://discussions.reallusion.com/t/faq-mastering-video-generation-with-text-prompts/17299)).
- **PixVerse:** strong at anime/2D, weak at photoreal.
- **LTX-2.3:** open weights, up to 4K50 with audio ([Techsy](https://techsy.io/en/blog/best-ai-video-models)).

The routing below combines those facts with the inferences in the notes. Rows without a link are synthesis (P).

| Look / job | First choice | Backup / notes |
|---|---|---|
| Anime action, sakuga energy | Kling 4.0 i2v from a cel still ([Higgsfield](https://higgsfield.ai/ai-anime-video-generator)) | Seedance 2.5; Grok Video 1.5 for punchy stylised i2v; build impact frames and stepping in post |
| Long anime runs | Happy Wan (up to 45 s per the Higgsfield anime page) | chain Seedance clips |
| Ghibli/Shinkai-inspired quiet scenes | Seedance 2.5 `omni_reference` from a Nano Banana 2 / GPT Image painted still | AI BG plates + code parallax |
| Feature-3D characters, mascots, vinyl toy | Seedance 2.x i2v (hands/faces) ([Higgsfield](https://higgsfield.ai/blog/ai-video-hands-faces)) (V) | Kling for physical comedy |
| Clay, felt, brick-style, object | Veo 3.1 (texture + Foley) or Seedance i2v ([Miraflow](https://miraflow.ai/blog/ai-claymation-prompts-clay-stop-motion-images-videos-2026)) (V) | always step to 12 fps in post |
| Paper cut-out, collage | short 3–5 s i2v from a layered still | code (GSAP pivots) is often better |
| Painterly / NPR / Spider-Verse-inspired | image model for stills, i2v with "maintain illustrated style" | expect drift to smooth CG; restore cadence and halftone in post |
| Photoreal dialogue, documentary | Veo 3.1; Kling 4.0 for multi-character lip-sync ([aimlapi](https://aimlapi.com/blog/best-ai-video-generators)) (V) | `intone` for performance from audio |
| UGC / iPhone realism | Kling or Seedance with handheld cues; Luma Ray 3.2 ([Luma](https://lumalabs.ai/news/ugc-style-ai-video-prompts)) (V) | Higgsfield Handheld / Wiggle |
| Product hero (orbit, robo arm, macro, splash) | Seedance 2.x i2v from an approved still | Higgsfield Lazy Susan / Robo Arm tiles |
| Exact camera path | Seedance 2.5 white-box / Kling 4.0 depth-video reference | Blender greybox |
| Multi-shot story | Kling 3.0 (6 shots, 15 s) ([fal](https://blog.fal.ai/kling-3-0-prompting-guide)) or Kling 4.0 / Seedance 2.5 30 s | Cinema Studio 3.5 `multi_shots` |
| Drive a character with your own performance | Kling 3.0 Motion Control / Genjutsu | Wan 2.7 motion transfer |
| Restyle real footage (anime, oil, watercolour) | Aleph 2 / Seedance `video_edit` / Kling Omni Edit | EbSynth 2 from a painted keyframe; Wan VACE locally |
| Relight / weather / sky on own footage | Runway Aleph 2.0 or Luma Ray3 Modify | sky matte + stock |
| Template VFX (melt, clones, earth zoom) | Higgsfield web Effects / Viral Presets | compositing map above |
| Cheap physics tests | MiniMax Hailuo (no audio) | — |
| Native 4K | Seedance 2.0 | upscale others last |
| Local / no credits on the RTX 3060 (12 GB) | Wan 2.2 5B / VACE 1.3B at 480p, LTX inference (quantised) | Wan 14B 720p and video LoRA training need 24 GB+ ([Apatero](https://apatero.com/blog/train-wan-22-loras-best-practices-2025)); untested here |
| Type, UI, data, logos, captions | HyperFrames/GSAP or Remotion | never AI |

**Ranking caveat.** No independent head-to-head benchmark of these models on stylised or stop-motion work was found. Every model ranking above comes from vendor or affiliate sources.

## Consistency workflow: lock pixels first, animate second, unify last

The dominant 2026 pattern is image-first. Lock a style frame and a character sheet as stills, generate every shot's keyframe from them, animate image-to-video with action-and-camera prompts, then unify everything in one post pass.

1. **Style bible.** Make one hero style frame, a fixed palette and a texture plate. Midjourney `--sref` (with `--sv` versions) can hold colour and grade across scenes ([Midjourney](https://docs.midjourney.com/docs/style-reference)). Lock one Higgsfield explainer preset or style key and check the first scene before generating the rest (local `higgsfield-faceless-video` styles reference).
2. **Character identity.** Higgsfield Soul ID is a trained face used in its Soul image models. Carry it into video by using a Soul image as a Reference Element or start frame ([Higgsfield](https://higgsfield.ai/blog/keep-ai-character-consistent)). Higgsfield's own pages conflict on whether Soul ID carries automatically into Kling, Veo and Seedance, and no independent test exists. For Seedance, use a headshot plus a full-body image, not multi-view sheets (which cause duplicates). Keep it to about 4–5 assets in total, because stability drops with more than four people ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md)). For Kling, keep subject descriptions identical across shots ([fal](https://blog.fal.ai/kling-3-0-prompting-guide)).
3. **Per-shot keyframes from the sheet, never text-only.** Then animate with image-to-video or start/end frames. Veo 3.1 interpolates between two images and Google pairs it with Nano Banana ([Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)). Keep lighting consistent across both frames ([Higgsfield](https://higgsfield.ai/blog/Kling-Start-End-Frames)). The start frame's aspect ratio governs the clip ([Higgsfield](https://higgsfield.ai/blog/A-Guide-to-Kling-Turbo-Start-End-Frame)).
4. **Chain continuity.** Use the last frame of one clip as the next start frame. At extension seams, trim about 6 frames from the end of the previous clip and 1 from the start of the next ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md)).
5. **Performance and restyle.** Kling Motion Control keeps faces consistent but supports only one element (the largest person) ([Kling](https://kling.ai/quickstart/motion-control-user-guide)). Clothing and backgrounds can drift in long clips ([invideo](https://invideo.io/blog/kling-motion-control/)). Aleph 2 restyles 2–30 s clips while preserving motion ([RunComfy](https://www.runcomfy.com/models/runwayml/runway-aleph-2/video-to-video)). EbSynth 2 propagates a painted keyframe through optical flow, which makes it the best fit for hand-painted looks because the keyframe is literally your art ([CG Channel](https://www.cgchannel.com/?p=170455)). The open-source equivalent is the Wan VACE ComfyUI restyle (Canny + DepthAnything V2 + a reference image) ([Comfy hub](https://comfy.org/hub/workflows/video-restyle-5931e9bdf9db/)). Lip-sync options: LatentSync, MuseTalk and Wav2Lip (open source), or sync.so and HeyGen (hosted) ([sync.so](https://sync.so/blog/the-best-free-open-source-lipsync-tools-2)).
6. **Unify in post.** One LUT or grade, one grain or paper overlay, one cadence. Use on twos for hand-made media and RIFE only for smooth styles. Upscale last.

When something drifts, first separate the two failure types. **Flicker** is a time-consistency problem (pulsing brightness or texture). **Morphing** is a structure problem (identity drift) ([positioniseverything](https://www.positioniseverything.net/how-to-fix-flicker-morphing-and-inconsistent-objects-in-ai-generated-videos/)). Then apply the fixes:
- Clean reference image, one simple action, short shots.
- Change one setting at a time.
- Review full-res exports, because previews hide flicker.
- Compare raw against upscaled or interpolated output, because post can introduce flicker.
- For hands: use resting poses, frame them out, or upload a reference of the exact hand pose ([Higgsfield](https://higgsfield.ai/blog/ai-video-hands-faces)).
- Mascots: forbid fingers explicitly (user's thig rule).

Seedance renders fewer subtitle artifacts in landscape than in portrait. Add "keep it subtitle-free" and "do not generate a logo/watermark" ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md)).

## Conclusion

Video models now handle motion and physics well. What they don't handle is the craft that makes a style read as authored: the held frame, the boiling line, the misregistered ink, the quiet beat of *ma*. These are deliberate imperfections, and models smooth them away by default. So the useful skill is splitting the work. Models supply plates, motion and organic chaos. A cheap deterministic post layer puts back the cadence, texture and timing. Code owns everything that must be exact. Seen this way, the user's rejection of flat code-only reels and their approval of Kling/Seedance object footage are the same lesson: AI worlds plus crafted finishing beat either alone. One concrete pipeline change follows. Make "step vs interpolate" a per-shot decision instead of running RIFE on every clip.

The biggest unknowns are empirical, not conceptual. Nobody has independently benchmarked which model holds a 2D or stop-motion look best. Higgsfield's web VFX templates may run on older models. The ffmpeg and Blender recipes marked (P) are sound practice but untested here. Before committing to a new look, the cheapest move is one 3–5 s image-to-video clip per candidate model, from the same style still, put through the same stepping and texture pass, and compared at 100% crop. The point is to validate the look, not to show the user a draft.
