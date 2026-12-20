<!-- freshness: verified=2026-12-17 ttl=365 topic=style-boxed-keyword-teaser -->
# Style: Boxed-keyword teaser (cold-open intro for a talk / podcast / long YouTube video)

Source: YouTube eJ3Y3SSYm7A, "How I Delegate Across Multiple Companies" (Varun Mayya, 2026-12), intro chapter 0:00-0:53,
studied frame by frame 2026-12-17 at the user's request ("learn how to make visuals and edit videos like that").
Template (rendered + checked): `templates/boxed-keyword/` (`boxed-keyword.js` + demo). Family code in `style-log.md`: **BK**.
Measured = from frames / transcript / loudness. Sound effects were judged from levels and spectrum, not by ear.

## Why it works
- The intro is the talk's strongest lines cut together, with no greeting. The talk itself only starts at 0:53 ("Awesome, guys").
- One job per layer: the **face** carries opinion, **type** carries the keyword, **cutaways** carry examples and stories.
- The type system never changes (one font, one accent, one position), so ~35 shots in 43 s (about 1.2 s each) still feel like one piece.
- Real photos, games, people and filmed-looking scenes do the visual work; code adds only type, colour cards and layout.

## Story order (copy this)
| Time | Beat | Line | Picture |
|---|---|---|---|
| 0-4 s | Surprising claim | "The best kind of people who run companies are the real-time strategy players" | face + boxed words |
| 4-9 s | Examples, then proof | Age of Empires, StarCraft; "excellent at running a company" | collage, flicker, 3 ghost-word cards |
| 9-11 s | The topic word | "because naturally they know how to DELEGATE" | full accent-colour screen, no face |
| 11-14 s | Why now | "in an era of AI, doing the task is easier" | 3 quick footage cuts, back to face |
| 14-43 s | Pains, one per line | bullsh*tted / seek out problems / incentive / excuses / brilliant but shy | face + boxes, broken by 2 acted mini-scenes |
| 43 s | Punchline, hard stop | "They QUIT, actually" | cut to black |
| 43-53 s | Title card | series name, then episode name | brush text on black smoke |

The middle raises problems and does NOT answer them. The answers are the reason to keep watching.

## Technique names (use in the motion spec)
| Name | What it looks like (1920x1080, 25 fps) | Build |
|---|---|---|
| **Boxed keyword** | Three lines: small kicker, ONE giant word in an accent box, small tail. White condensed caps (looks like Anton). Left edge x 130, kicker cap height ~68 px, kicker left-aligned, tail right-aligned to the box edge. Box up to ~984 px wide; short words go taller (SHY ~400 px box), long ones thinner (NEVER UNDERSTAND ~170 px) | `BK.caption` (key size auto-fits, capped) |
| **Zero-frame word pop** | Every word just appears, 1-2 frames BEFORE it is spoken. No fade, scale or bounce. Its final place is reserved, so nothing shifts. The whole block vanishes on the next phrase | `BK.caption`, `lead: 0.04`, whisper word times |
| **Left-third scrim** | Speaker on the right third, wall on the left darkened with a soft gradient so white type reads | `.scrim` |
| **Phrase reframe** | The framing changes with most new phrases (small punch-in, wider, other side of the stage). This hides the joins between lines taken from different minutes | 1.0 / 1.12 / 1.25 crops, top-anchored, never crop the head |
| **Collage burst** | Cream paper (#f8f3ee). A COLOUR hero picture in the middle, B&W pictures and cut-outs slide out from BEHIND it, then tuck back in. The hero swaps with a hard cut on each spoken example | `BK.collage` |
| **On twos** | Collage and cards hold each pose for 2 frames (12.5 poses/s): the handmade feel. Footage and captions stay at full rate | `BK.twos(ease, dur)` |
| **Flicker run** | One centred picture swapped every 2 frames, 4-5 pictures, each a bit wider, landing on the named thing and holding | `BK.flicker` |
| **Quadrant slip** | A quarter of the picture slides out ~40 px up-left for 4 frames, then hard cut: a tiny anticipation | clip-path copy + 2 poses |
| **Ghost-word card** | Flat colour card (90% of frame, paper border, light grain), giant same-colour word at ~16% white, B&W cut-out standing in front and covering some letters. One card per list item, new colour each (orange #db6c3e, lilac #999df5, green #80be91), ~0.5 s each, drifts ~60 px into place then hard-cuts | `BK.card` |
| **Colour flood** | Full accent screen, kicker builds word by word, then the topic word fills the width with no box | `.bk-flood` |
| **Acted mini-scene** | A 2-4 shot film of the line: hand passes a termination notice > man reads it; types > FATAL ERROR > shuts laptop > texts boss "Not possible to do". Same man, burgundy jumper, lamp, night skyline in every shot. No captions over it | below |
| **Blackout title** | Hard cut to black and near silence for ~2 s, then the one big hit (-8 LUFS momentary) as the title paints on | below |

## How to make the visuals
1. **B&W cut-outs:** real photo > background removal > `grayscale(1) contrast(1.12)`, feet or chest on the card's bottom edge.
   Keep people B&W and the card coloured: that one rule makes unrelated photos look like one set.
2. **Collage:** 4-6 B&W pictures about the topic, one colour hero per spoken example. Square corners, no shadows, no tilt.
3. **Acted scenes** (they look AI-generated, unconfirmed). Write a fixed "world line" first (person, clothes, room, light, lens)
   and reuse it word for word. Shot grammar: overhead hands > medium face > over-screen insert > front low angle. Make ONE approved
   character still, then image-to-video from it. Higgsfield only after a yes + cost (SKILL §0d). Free route: stock with one grade.
4. **Screens inside scenes:** build the terminal or chat in code and composite it. AI text garbles, and the insert is where viewers read.
5. **Rights:** the reference uses game art and celebrity photos. For our videos use the user's own, licensed, press or public-domain
   pictures. Never generate or alter a real person's likeness.

## How to edit it (order of work)
1. Transcribe the full recording with word times. List 12-15 lines that are a claim, a pain or a joke and work without context.
2. Order them: claim > examples > topic word > why now > pains > best punchline LAST. Cut every breath. Stay under ~45 s.
3. Pick ONE keyword per phrase (noun or verb that hurts or surprises). 2-5 words in the kicker, 0-3 in the tail.
   Captions must match the audio. Hinglish stays Roman-script (Anton has no Devanagari).
4. Assign pictures: list of examples > collage; list of categories > ghost cards; topic word > flood; "imagine this" story > acted scene;
   opinion > face. Never run more than ~10 s of face + boxes without a cutaway.
5. Skip captions over cutaways, and on throwaway phrases ("the larger you get" has none).
6. Sound: steady low bed under the voice; teaser is loud (about -12 LUFS momentary vs about -18 in the talk). Save the ONE deep hit
   for the title (bass-boom rule). Light paper/click sounds on collage and cards are our addition, not confirmed in the source.

## Adapting to our formats
- **9:16 reel:** same block at x 70, colW 940, in the empty area beside or above the head; never over the face. Cards 4:5 on paper.
  Speaker keeps the real room. Boxes about 4-6 s at a time, then a full-screen cutaway.
- **Title card:** the source spends ~9.5 s on black. Use <= 2.5 s on YouTube, and none on reels (no static or logo cards).
- **Accent:** change the colour, font pairing or box shape per video. Orange + Anton is this creator's look; linkutm may use its own orange.
- **Motion law:** zero-frame pops are deliberate here, so life must come from reframes, on-twos cutaways and shot changes (nothing static > ~1.2 s
  apart from the final keyword).
