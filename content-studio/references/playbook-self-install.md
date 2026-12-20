<!-- freshness: verified=2026-12-14 ttl=365 topic=playbook-self-install -->
# Playbook: "watch it install itself" reel (learned 2026-12-14 from the `self-install-reel` skill)

Source: `Downloads\self-install-reel-skill.zip`. Reference post: an electrician's reel "How to install / A bathroom fan"
(Dec 1 2026, ~405K likes): job photos animated so the parts move into place BY THEMSELVES, nobody touches anything.
Fits any trade / local business / physical product (install, assembly, set-up, display, packing an order).

**ASK FIRST (user rule 2026-12-14): paid route or native route?** Show both with costs and let the user pick.

## The format (both routes)
- 9:16 1080x1920, 30 fps, 30-45 s, **music only, no voice**.
- Hook: two black rounded boxes with white bold text, "How to install / A bathroom fan", first box top at y=386, on
  screen exactly 3.0 s then a hard cut off. (Our "animate everything" rule: we may animate the box in/out, keep it short.)
- Camera walks in to the work and back out; each step holds a beat, then the next starts. Ends on the finished job held ~1 s.
- 7-10 step photos for 30-45 s. ONE change per photo. Duplicate photo in a row = drop it.
- Caption honesty: "Made with AI from my own job-site photos" / name the model if you say how it was made.

## Route A: paid AI (their pipeline) - about $1.80 / ~40-45 Higgsfield credits per reel
1. Real job photos in order (best: real reads as real) -> upright, crop 9:16, contact sheet.
   OR one start photo + list of steps -> each step photo = an EDIT of the previous photo.
2. **Step edits** (Higgsfield `seedream_5_0_flash`, 2k, 0.5 cr): wrapper prompt
   "Edit this photo. Keep everything exactly the same: same room, same camera position, angle and framing, same light,
   same objects in the same places, same colors and the same phone-photo grain. Change only this: <change + position
   words>. No people, no hands, no text, no logos."
   First photo with no real one: `gpt_image_2_6` medium 1k (1 cr) "A real, unedited iPhone photo, vertical, taken by a
   handyman before a job ... not staged, not a render. No people, no text, no logos."
3. **Close-ups by CROP, never by prompt** ("same room but closer" drifts). Crop the wide photo, edit the crop, then PASTE
   the edited crop back into the wide photo with a soft edge for the pull-back. Wide and close always match.
4. **Clips**: first frame + last frame video, `wan3_0` 480p, no audio, 5 s (one small change) / 6 s (camera move +
   change), 0.75 cr/s. Max 8 at once. Kling 3.0 Omni melted rigid metal; Hailuo 2.3 refuses an end frame.
5. **Clip prompt**: the parts move BY THEMSELVES, in order, plus the camera. Example: "Handheld phone video of a wall,
   the camera stays on the wall with a little natural hand shake. The flaps of the small cardboard box fold open by
   themselves, a black steel TV wall mount bracket rises out of the box, floats up and presses flat against the wall, and
   four silver bolts spin into it by themselves... Nobody is in the shot, no hands, no people. Real materials, realistic
   physics, smooth motion."
   - **Name the END state the last photo shows** ("its plug pushes itself into the white wall outlet right below it"),
     otherwise it snaps into place in the last half second.
   - Anything in the start photo but not in the end photo needs an exit ("slides out of frame", "folds flat and slides
     away") or it melts.
   - Wide -> close-up pair = "the camera walks slowly toward the wall and stops close to it"; close -> wide = "pulls back".
6. **Preview only risky pairs** (3 s 480p): big change + camera move, whole object arriving, part from off-frame.
   Simple pairs go straight to final (a final is a new roll, previewing everything doubles the bill).
7. False NSFW blocks on words like "bedroom", "girl": say "the room", "the wall" and retry.
8. Seedream drifts the light a little each edit (reads as time passing). To avoid it, edit from an earlier photo.
9. One ledger line per paid call -> real receipt (reel cost vs one-time research cost).
Our rules still apply: Higgsfield yes/no asked, credits block in the plan, keep 400 credits, no job without an explicit go.

## Route B: native (code only, 0 credits) - what we can do without any AI
The "it really moved by itself in real life" illusion needs a video model. Natively we make a clean motion-graphics
version instead. Tell the user this trade-off plainly.
- **B1. 2.5D from real photos** (user shoots the steps): cut the moving parts out of the photos (manual masks / polygon
  in code; free local background removal like rembg only if the user allows local AI), then animate the parts flying
  into place with the motion-design curves (fast entrance + light overshoot, 4/3/6-frame contact squash, staggered
  3-6 frames), screws as vector spins, slow Ken Burns push between photos, a crossfade only UNDER moving parts so the
  background change hides. Click / thud / whoosh foley (no pings).
- **B2. Full 3D rebuild** (Three.js / HyperFrames): model the parts simply (boxes, cylinders, bevels), real light kit
  (key, rim, dark band), contact shadows, parts assemble with physics-like arcs (`y - h*sin(pi*u)`). Original, no AI
  look, any angle.
- Same format rules as above (hook box, no voice, music bed, ~30-45 s, end hold).

## QA (both routes, all native)
- Per clip: contact sheet at 4 fps (`ffmpeg -i clip.mp4 -vf "fps=4,scale=180:320,tile=12x6" sheet.jpg`).
- Numbers that point you to frames (rebuild their check.py idea): start_match / end_match = mean abs diff between the
  first/last frame and the step photo (<~12 of 255 good; high end_match = it never reached the end photo and will jump at
  the cut); max_jump = biggest frame-to-frame change and when (spike = hidden cut, flash, melt); still = share of frames
  with almost no motion (>60 % feels dead -> trim or speed 1.1-1.2x).
- Redo when: hands/people appear, a solid part bends or melts, text turns to garbage, something pops instead of moving,
  the room warps in a camera move. Small cord-thickness wobble is fine.
- **Stitch with no gaps**: drop the LAST frame of every clip except the last (it equals the next clip's first frame).
  Per clip trim [in, out], speed 1.0-1.2, hold on the last clip.
- 480p upscaled to 1080x1920: Lanczos + LIGHT sharpen only (`unsharp=5:5:0.55:5:5:0`); harder makes wood grain crunchy.
- Whole reel sheet at 3 fps + frames 0.1 s before/after every boundary: they must match. Hook inside the IG safe zone
  (x 120-960, y 230-1480).
- Mixing one generated photo into a set of real ones stands out: keep the whole set the same kind of phone photo.

## Side-by-side post (optional)
Reference left, ours right, label pills ("Original - 405K likes" / "Made with Claude - $1.80"), 1080x1350 for X/IG,
1920x1080 for YouTube; plays OUR music, length = shorter video. Use real numbers rounded down; only show clips you may show.

## Conflicts with our rules (SKILL 8a wins)
- Their paid "preview risky pairs" step is a rendered draft: only do it if the user agrees (8a Drafts), and include the
  preview credits in the plan's credits block. Otherwise check the photo pairs + prompts carefully and render finals once.
- Their static hook box: our Motion law wants it animated in/out (keep the 3 s length and the hard cut feel).
- Music-only reel: master about -10 LUFS (8a Loudness), not -14.
- Tool menu (SKILL 0d) decides Route A vs B and whether free local AI (rembg) may be used for cut-outs.
