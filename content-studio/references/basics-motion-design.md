<!-- freshness: verified=2026-12-14 ttl=180 topic=basics-motion-design -->
# Motion design basics (learned 2026-12-14 from the `motion-design-studio` skill)

Source: `Downloads\motion-design-studio.zip` (SKILL.md + render.py / sculpture.py / audit.py, pure Python + numpy + ffmpeg).
**100% native: no AI, no account, no GPU, 0 credits.** Use these basics on every code-built video (HyperFrames, Remotion,
Three.js, Python). They sit under our Motion law (SKILL.md 0m) and named-motion-spec rule. Where they conflict, our user
rules win (see "Conflicts" at the end).

## 1. Start with the change the viewer should see
- Write the premise in ONE line ("a creator turns a design into a paid order").
- Pick ONE object the viewer tracks from the first frame to the last. It changes role, it does not get replaced:
  file -> product card -> docks into checkout -> thumbnail on the receipt. Every pose needs a reason.
- ONE action + ONE visible consequence. ONE visual signature tied to the product (chrome surface, folded sheet, moving
  aperture). Editing tool: a selection becomes the export. Analytics: the selected range becomes the chart.
- Keep type, numbers, logos, cursors, fine UI as separate vector/text layers. Use a real mesh/scene graph for anything
  that turns in depth.
- Illustrative screen vs documented product flow: real offers use approved copy and prices. Concept values stay consistent
  and are mentioned at handoff.
- Loose brief default: 10 s, 60 fps, 1920x1080 or 1080x1920.

## 2. Block the edit before polish (beat table)
Every beat gets: time range, picture + direction of travel, what must read, sound cue. Example (10 s product film):

| Time | Picture and movement | Must read | Sound |
|---|---|---|---|
| 0.00-0.43 | close on a rotating detail, pull back as the product edge enters | shape, material | dry contact |
| 0.43-1.95 | other cards fan behind the hero, two lines revealed through masks | the promise | 2 small offset taps |
| 1.95-2.74 | side cards leave, hero arcs to its checkout slot | same product | one latch when it seats |
| 2.74-3.80 | price settles, pointer enters, button compresses | name, price, action | click at contact |
| 3.80-4.42 | circle expands from the pointer tip, scene swaps at full coverage | acknowledgement | brief rounded impact |
| 4.42-5.65 | paper reveals from a fixed slot, pull audio back before impact | outcome pending | sparse roller ticks |
| 5.65-7.23 | stamp hits, a few particles fall with gravity | confirmed result | strongest transient |
| 7.23-8.19 | accent colour sweeps across in staggered diagonal planes | into brand | one restrained landing |
| 8.19-10.00 | mark assembles, wordmark reveals, hold | brand + next step | decay to a clean end |

Frame maths: place events in SECONDS, convert once. Frame i renders at i/fps; the last frame is round(seconds*fps)-1.
Seed random things (particles) once so a still, a partial re-render and the full export agree.

## 3. Motion rules (numbers)
- **Timing**: separate anticipation, travel, impact, settle. A 60 fps button press = 4 frames compress, 3 rebound,
  6 settle. Secondary objects start 3-6 frames apart. Small details travel less than the main object.
- **Curves** (u = clamp((t-start)/(end-start), 0, 1)):
  - camera travel: smoothstep `u*u*(3-2*u)`
  - fast entrance: `1-(1-u)^4`
  - light overshoot: `1 + 2.32*(u-1)^3 + 1.32*(u-1)^2`
  - spring the CARRIER (card, box); keep the text inside it crisp. The final logo pose is geometrically exact.
- **Arc travel**: interpolate the endpoints and subtract `height*sin(pi*u)` from screen Y.
- **Re-parenting without a jump**: new local transform = inverse(new_parent_world) x old_world at the handoff frame,
  then animate to the destination. Check the frames on both sides of the handoff.
- **Depth**: rotate real geometry and its normals together, keep the studio light fixed so highlights slide across the
  surface. Light kit: one broad key, a narrow rim, a dark reflection band, a weak accent bounce. Tight contact shadow,
  wider cast shadow as the object rises.
- **Type**: animate clipped baselines or whole words through masks. Measure the real font at final size (accents,
  descenders). Re-check the longest price / name / CTA after any copy change. Cursor tip stays on target while its body
  clears the label.
- **Detail test**: every added detail (moving reflection, contact squash, particles) must help read material, motion or
  consequence. If it competes with the claim, lower its opacity or count.
- **Fast moves**: step through the fastest move frame by frame. For judder, render 3-5 subframes over ~half a frame and
  average in linear light (motion blur). Keep the text pass sharp. Cache static backgrounds/geometry for slow renders.
- **Prototype the hardest 2 seconds first** before committing the full render.

## 4. Technique recipes (all code-only)
- **Chrome object on print**: sweep a circle along a closed 3D curve (local frame from tangent + perpendicular, use
  parallel transport where the tangent nears the up axis), join rings into a mesh. Reflected view direction samples
  narrow + wide light bands; always keep a dark band next to a highlight so it reads as metal on a phone.
- **Embossed token / coin**: bevelled cylinder; rasterise the approved logo into a signed distance field, raise and bevel
  it on the face, ridged rim via angular normal modulation. Spin slows as the face turns to camera, then swap to the flat
  vector logo when the silhouettes match. Never distort the logo (see our never-modify-the-logo rule).
- **Interface -> physical object**: re-parent the card only when both share a pose. Paper comes out from behind a printer
  lip through a fixed clip; barcode/amount/title live in paper coordinates. Stamp impact: compress, shift the paper a few
  px, both recover. Particles: `x=x0+vx*t`, `y=y0+vy*t+0.5*g*t*t`, spawned outside the amount's bounds, second group a
  few frames late.
- **Cinematic orbit reveal**: real orbit around a lit 3D subject with near / middle / far objects so parallax is obvious.
  Camera and any on-screen readout driven by the SAME angle parameter. Bright effects composited in linear light; check
  the brightest frame for clipped text and NaN pixels.

## 5. Recompose for each format
Anchors per layout: headline, hero, interaction target, safe text area. Landscape: copy on the left third, object on the
right third. Portrait: headline stacked above the object, object bigger, click target clear of platform buttons.
Recompute travel distances, masks, cursor positions; a radial wipe's final radius comes from the farthest corner.
SAME event times across all layouts. If the source is flattened and can't reflow, say so and choose crop vs rebuild.

## 6. Sound that follows the edit
- Music, effects and voice on separate tracks. A few precise contacts, quiet gaps between them.
- Trim leading silence from samples; attack sample = round(event_seconds * sample_rate). Pan to match the object.
  Check in mono.
- Tension: narrow the sound in the setup, bring small details closer together, **duck the bed 150-250 ms before the hero
  impact**, restore weight exactly when the result appears. Keep reverb tails out of that pause.
- If the mix feels noisy, remove broad swishes, long mechanical loops and too many bright ticks first.
- **Audio-only revision**: keep the picture stream untouched and prove it:
  `ffmpeg -n -i approved.mp4 -i mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart rev.mp4`
  then compare `ffmpeg -v error -i FILE -map 0:v:0 -c:v copy -f hash -hash sha256 -` on both files.

## 7. Render and verify
1. Review: hook frame, most crowded frame, the interaction, the result, the end card, and the frame before/after every
   cut, at phone size AND at 100%.
2. Low-res motion proof first: watch for teleports, left-behind shadows, type crossing a mask, particles over price/logo.
3. Export to a NEW filename: H.264, yuv420p, Rec.709 tags, constant frame rate, +faststart, 48 kHz stereo AAC.
4. Decode end to end: check size, fps, frame count, duration, audio present. Their `audit.py` idea (rebuild natively):
   decode every frame at 128x72 grey, mean abs diff per frame, flag one-frame excursions
   (min(|prev-cur|, |prev-older|) high = flash/dropout) and near-black blocks; then LOOK at those frames before changing
   anything (a real flash can trigger it).
5. Keep the approved previous version. Only claim tests you actually ran.

## Conflicts with our rules (ours win)
- Loudness: they start music mixes at -14 LUFS. User rule: music-only promos about -10 LUFS (feedback_louder_music_master).
- Their "restrained" sound and calm beats are a starting point only; our Motion law (SKILL 0m) and launch-energy rules
  ask for more motion and bass where the brief is a launch/hype piece.
- Drafts: their "low-res motion proof" step conflicts with SKILL 8a (no rendered drafts/previews/motion tests unless the
  user asks). Check motion on stills + contact sheets + the 18-frame review sheet instead; render the final once.
