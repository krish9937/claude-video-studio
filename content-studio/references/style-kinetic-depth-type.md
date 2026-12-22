# Style KT: "Kinetic depth type" talking head (user favourite, 2026-12-22)

Reference: https://www.instagram.com/reel/DhNBZDsSfpk/ (@hypervisuals.in, agency promo "Business owners, this one is for you",
28.4 s, 20.4K likes). Studied frame by frame in Chrome (canvas grabs from the player, nothing downloaded). The user said:
"i really liked this editing style". Family code **KT**. Fits talking-head reels (the user's own footage), agency/brand promos, value reels.

## What it is, in one line
No subtitle band at all. **Every spoken phrase becomes a designed type layout** around the speaker: one hero word huge,
the filler words tiny, placed at different depths (behind the person, in front of them, sweeping past the lens), on a camera
that keeps moving. Typography IS the B-roll.

## The look
- **Footage:** a real, warm, softly lit room (curtains + red sofa), speaker seated mid-frame, wide enough to leave sky above the head.
  Shot on a slider/gimbal with a **blurred foreground object** (decor statue) so pushes show real parallax.
- **Palette:** white + ONE accent (orange→amber gradient, #FF8A00 → #FFC23A) with a soft outer glow. Nothing else.
- **Type pair:**
  - Hero words in an ultra-condensed heavy display face (Anton / Bebas Neue / Oswald 700 / "Druk"-like), all caps, gradient fill,
    sometimes a 3D extrusion (stacked darker-orange shadow) and a light top highlight.
  - Support words in a clean grotesk (Inter / Helvetica Neue), lowercase, 2–5x smaller, white, often stacked one word per line.
- **Contrast of scale is the whole trick:** "look into your" at ~40 px sits over "EYES" at ~600 px tall.

## Technique names (what each moment does)
1. **Defocus slam (hook, 0.3 s):** the room snaps out of focus (gaussian blur 12–20 px) while 3–4 huge white words
   ("So I'm gonna") whip in tilted ~-12°, stacked tight, with directional motion blur. Focus returns on the next phrase.
2. **Hero word behind the head (depth sandwich):** a giant condensed accent word ("EYES", "RECOGNITION") sits BEHIND
   the speaker. She's cut out over it (matte), so her head and hair occlude the letters. Support words sit above in a row.
3. **Design-tool selection box:** a dashed white bounding box with corner handles traces around the hero word as it lands
   (Figma/Canva "selected" look). Used once or twice, not every word.
4. **Hero word in front:** lower on the frame ("BUSINESS" over the legs/lap) the word is IN FRONT of the person,
   so depth alternates: behind the head, in front of the body.
5. **Letter rise:** hero words reveal letter by letter rising from a baseline mask (stagger 0.03 s), with small framing words
   on either side ("gets your / BUSINESS / rolling").
6. **Text on a path:**
   - an arc/halo around the head ("we at HYPER VISUALS", "nobody cares");
   - a circle that rotates ("until it actually stands out");
   - a big diagonal sweep from the bottom-left corner ("when I say this").
   Always with an accent swoosh line (a thick orange stroke drawing along the same curve).
7. **3D plane words:** phrases laid on a tilted 3D plane (rotateX 50–60°, rotateZ -15°) like text lying on a floor
   ("But not showing it off"), or a 3D spiral ("will get you nowhere") that rotates as it reads.
8. **Foreground fly-past:** a huge motion-blurred white 3D word crosses IN FRONT of the lens (scale 3x, blur 10 px). It's
   the foreground parallax layer.
9. **Tag that morphs:** a small accent box with one word ("Brand") pops in, then morphs into a starburst/badge on the next beat.
10. **Dot-beam:** a diagonal cone/beam shoots out from a hero word, filled with an accent dot/halftone pattern, and a tiny line
    of text rides along it ("visible to the right").
11. **Sliced word:** hero word split into 3–4 horizontal slices offset sideways (glitch offset) that snap together.
12. **Face-tile shuffle:** on "we are trusted by…" the speaker's face breaks into 6–10 square tiles that drift and shuffle,
    then reassemble (photo-mosaic / cubist break-up). One-off moment.
13. **Logo tile grid + cursor:** proof beat. A 2x2 grid of rounded accent tiles with white client logos floats behind/above
    the head, starts defocused and sharpens. A mouse cursor glides over the tiles, and each lifts (scale 1.06 + shadow) on hover.
14. **Transitions between framings:**
    - a whip blur (directional blur 0.15 s);
    - glitch strips (frame sliced into horizontal bands that offset + a cool tint flash);
    - a pixel-block mosaic;
    - a defocus pull.
    Never two of the same in a row.
15. **CTA stack:** small "so why wait" → giant accent "DM US" at the top → a huge white stacked phrase that bleeds off the
    right/bottom edge ("let's get your brand rolling"). Then a short logo sting: chrome/silver logo with a light sweep on
    black, tagline under it in white + accent.

## Pacing and camera
- A new type layout on EVERY phrase (every 0.6–1.5 s). Nothing holds longer than ~1.5 s; old words leave as new ones arrive.
- Reframes every 1–3 s between wide (full sofa), medium, close-up and side-offset. Mix real camera pushes (foreground parallax)
  with digital punch-ins (needs a 4K source to keep it sharp).
- Speech starts at frame 0. Words land ON the syllable (word timestamps).
- Total ~28 s; proof (logos) at ~65 %, CTA in the last 4 s, sting ~2 s.

## Rules when we build it
- One accent colour per reel, picked for THIS story (don't reuse orange every time; the user rotates styles). Keep white for support.
- Max ~4 hero words per 10 s, so the hero words stay special. Everything else is small support text.
- Hero word behind the head only when the matte is clean around the head (see `style-depth-sandwich.md`: RVM at 720p,
  dilate, largest component). Words in front: lower half only, never over the face or mouth.
- Keep the speaker's face clear 100 % of the time (except the one face-tile moment). Type never covers the mouth.
- The user's own room stays real ([[keep_real_room]]). No replaced backgrounds.
- No subtitle band, but every spoken word still appears somewhere on screen (accessibility + muted viewing). Keep the exact
  spoken words (Hinglish stays Hinglish, Roman script).
- Glow on the accent words only; no neon/purple. Grade neutral-warm, never yellow-tinted skin.
- Text appears with motion blur only while moving; holds are pixel-sharp.

## How to build it in HyperFrames (recipes)
- **Matte:** `rvm_fast.py` → alpha video → speaker layer `<video>` with alphamerge (VP9) stacked over the type layer. Order:
  footage → behind-type → speaker matte → front-type → fly-past layer.
- **Defocus slam:** `filter: blur()` tween on `#bgv` (and the matte copy) 0 → 16 px in 0.08 s, back to 0 at the next phrase.
- **Condensed gradient word:** `background: linear-gradient(180deg,#FFD36A,#FF8A00); -webkit-background-clip:text; color:transparent;`
  plus `filter: drop-shadow(0 0 18px rgba(255,140,0,.55))`. Extrusion = 6–10 stacked `text-shadow` steps in a darker orange.
- **Selection box:** absolutely positioned div with a `2px dashed #fff` border + 4 corner squares; scale from 1.15 → 1 as the word lands.
- **Text on a path:** inline SVG `<path>` + `<textPath startOffset>`; tween `startOffset` 100 % → 0 % to make the text run along it.
  Rotate the parent for the circle version. Swoosh = the same path with `stroke-dasharray` drawn on.
- **3D plane:** parent `perspective:1200px`, child `transform: rotateX(55deg) rotateZ(-14deg)`, tween translateZ/rotate.
- **Letter rise:** split into spans, each inside `overflow:hidden`, `yPercent:110 → 0`, stagger 0.03.
- **Sliced word:** 4 copies of the word, each `clip-path: inset()` to one band, offset x ±40 px → 0.
- **Face tiles:** 8 divs with `background: url(frame.png)` at the face crop, `background-position` per tile, drift x/y/rotation,
  then back to the grid (one frame grab of the face from the cut).
- **Dot beam:** a clip-path polygon cone filled with `radial-gradient(circle, #FF8A00 35%, transparent 36%)` at 40 px, scaled from the origin.
- **Logo tiles:** real client logos only, from the brand's own files (never AI-drawn). Cursor = SVG arrow on a GSAP path.
- **Transitions:** whip = `filter: blur(14px)` + x shift for 4 frames; glitch = 6 band clones with clip-path inset offsets and
  a cyan tint flash; mosaic = CSS `image-rendering:pixelated` on a down-scaled canvas copy, or 12x20 grid cells flipping.

## Sound (not heard; the study was visual only)
The visual rhythm implies a punchy music bed cut to the phrases plus whooshes on every fly-in and whip. Follow the user rules:
no repeated bass booms, ElevenLabs custom SFX made per moment, a new music track each reel.
