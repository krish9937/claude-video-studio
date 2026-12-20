<!-- freshness: verified=2026-12-16 ttl=365 topic=style-cinematic-essay -->
# Style: Cinematic essay (real stock + archive montage)

Source: IG reel DfjvaKBRf1z ("a @thisatharv special for @claudeai", 74 s, 16:9, music only, house track), studied 2026-12-16.
Second batch, same day: AI anime short De7B1SHMWO9, AI 3D fan film De4Xt3boguv, motion showreels DdwCXaQIHNU + DeF8z3XoLdh.
Notes + frame descriptions: `E:\video studio and claude work\work\ref-reels-dec16\notes.md`.

**Why it works:** it's made of REAL pixels (stock, archive interviews, museum scans, old engravings). Code supplies only type and
masks, so it never reads as "AI-made" or "flat CSS", which answers the 2026-12-15 visuals complaint (SKILL §0v). The rhythm comes from
the music: cuts land on the beat, and type appears in the gaps.

## Technique names (use these in the motion spec)
| Name | What it looks like | How to build it |
|---|---|---|
| **Typed micro-word** | One small word ("long before") typed centre-screen on off-white, scattered `< > / //` code glyphs drifting, one orange glyph per word | HyperFrames text + per-glyph GSAP drift; 0.4–0.8 s per word |
| **Thumbnail bloom** | A tiny photo thumbnail sits in the white void, then scales to full frame and becomes the footage | scale 0.08 → 1 with expo-in, hard cut to the clip on the beat |
| **Beat montage** | Real clips cut every 0.25–0.4 s on the beat, one idea (time, progress, cities), e.g. a city timelapse day → dusk → night in 4 cuts | ffmpeg trim list from beat grid (`librosa` onsets); clips ≥ 1080 p |
| **Act card** | "< ACT II — THE NETWORK >" in thin sans, key word orange, over a slowly rotating constellation / node network | canvas nodes + lines, slow rotate; 1.2–2 s |
| **Archive interview** | A real old interview clip (90s video look), sometimes a single colour-INVERTED frame as a flash transition | real footage only; `negate` filter on 1–2 frames |
| **Museum scan** | Object (arrowhead, product, device) centred on a fine grid with HUD labels, measurement ticks, scan-line reveal | PNG cut-out + grid SVG + mono labels, clip-path scan |
| **Engraving line-up** | Old engraving illustrations (ascent of man), one appears per beat, serif quote line under them | public-domain engravings (Wikimedia/Old Book Illustrations) |
| **Word wall** | Whole frame of grey words in rows drifting sideways; ONE word gets a white box and stays sharp ("computer") | rows of text at 3 speeds, focus word in a white plate |
| **Porthole** | Footage/maps seen through a circle like a microscope or lens, vignette edge | CSS circle mask + inner slow rotation |
| **Scan / medical insert** | MRI, X-ray, blueprint: technical imagery behind a 2–3 word line ("we built a") | real PD imagery; left-aligned text |
| **Collage stack** | Real tweets, terminal lines ("Write(frontend/…)"), film photos piled at angles | real screenshots on cards, 2–4° rotations, staggered drops |
| **Serif quote line** | One elegant serif sentence at the bottom ("Civilisation has never moved forward by standing still —") | 1 line, slow letter-spacing settle |
| **Signature end** | Soft sky footage + handwritten creator signature/logo | real clouds clip + SVG signature stroke draw |

## Applying it to a talking-head reel (user's own footage)
The speaker stays the anchor (never scaled, real room). Between and behind lines, use 0.3–1.5 s cinematic inserts: beat
montage for scale/time ideas, word wall for "every single…", porthole/museum scan for a hero number, act cards to chapter
the story (ACT I / II / III), and an archive clip only if a real one exists and can be used legally. Captions stay minimal (serif or thin sans), never
sticker/pill style. Music: driving house/club, cuts on the beat.

## Sourcing
Real clips: Pexels / Pixabay video (free, no attribution, avoid visible brands/faces in ads), Wikimedia Commons / Internet Archive
for archive + engravings (check the licence per file). **Ask before downloading** (user 2026-12-16: "don't download anything"
was about tools, but always confirm stock pulls). Clips must be ≥ output resolution.

## The AI-film references (R2 anime short, R3 3D fan film)
Need generated characters (Higgsfield / Kling); only on a Higgsfield yes. Reusable editing moves without AI: diagonal split
panels (two shots side by side, angled divider), extreme-close-up reaction punch-in, whirlpool/spin transition, mid-film
title signature.
