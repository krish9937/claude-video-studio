<!-- freshness: verified=2026-11-30 ttl=365 topic=playbook-story-comic -->
# Playbook: animated STORY promo (motion comic). Benchmark = linkutm "momo truck" (2026-11-30)

User verdict on the final: **"this video is amazing and even the style is amazing, story, hook everything is amazing."**
This is the benchmark for any animated, character-led product promo (SaaS or local business), in comic style or any other
illustrated look made with Higgsfield. Build notes (Kling, QR tracking, voice swaps, RAM) are in `production-lessons.md`
2026-11-28 → 11-30; this file is the **recipe for why it worked**. The full one-shot brief that produced it lives on the user's
Desktop (`linkutm-PROMPT-momo-truck-comic-GPU.md`). Copy its structure for the next one.
**Companion file:** `playbook-story-motion-comic.md` = HOW to build it: the 15-step pipeline, every error from this build with
its prevention (Kling ref-sheet splices, QR tracking ROIs, GSAP render order, 3D black frames, voice swaps, masked words,
RAM limits) and the QA gates. Reusable scripts: `templates/motion-comic/`.

Film facts: 16:9, 3840×2160, 60 fps, 72.6 s, −12.4 LUFS / −1.5 dBTP, ~284 Higgsfield credits (13 Kling 4.0 clips + 22 Nano
Banana Pro images), 3 ElevenLabs voices, everything app-related code-built.

---

## 1. The story formula (copy this shape)
1. **One relatable person with a PHYSICAL daily problem** the product solves. The momo truck moves every day → customers
   can't find it → the phone drowns in "Where are you?" DMs. Physical and visual beats abstract ("links get messy").
2. **One real-world object = the product's anchor.** The QR sticker on the truck window. It's **visible, unexplained, in
   frame 0** (rewatch reward), slapped on at the turn ("One sticker. Done."), scanned, and still there next day ("SAME QR!").
3. **A running-gag side character with setup → payoff.** Bunty is always at yesterday's spot (empty gate, tumbleweed,
   freeze-frame "Bunty. Wrong spot. Again.") → at the payoff he's first in line ("First in line! Finally!" + WOO-HOO!).
   The gag carries the middle of the film and makes the payoff emotional, not just informational.
4. **Product = the turn, shown in the REAL app** (code-built UI): each feature said as a RESULT for the person ("Today's spot on a
   map. The full menu. Order on WhatsApp. Tonight's special… scheduled for six.").
5. **Proof that fits the story:** "the menu wins… every night" = per-button taps (never sales).
6. **Showcase beat before the CTA** (~6 s): the general product range in the real UI ("Forty-one looks. Any block you need.
   Your own QR… even your own domain."), then the CTA on a moving shot (truck drives into the sunset, phone with logo + URL +
   "Claim your name" press). No outro card.

## 2. The hook
- **A question with a number + the answer already on screen:** "This momo truck changes location every single day… so how do
  two thousand people still find it?" over a crowd at the truck with the QR visible and phones up; map pins pop over the crowd.
- Spoken at frame 0, captioned at frame 0, the truck moving at frame 0.

## 3. Fun density (why nobody got bored): a gag or stamp every ~5–8 s
| Device | Used for |
|---|---|
| **Onomatopoeia stamps** (Bangers-style, orange fill, ink stroke, yellow shadow, rotated) | BZZT! (DMs), SLAP! / DONE ✓ (sticker), POP! (each block), SAME QR!, WOO-HOO!, POW! (winning tap count), YOUR QR! |
| **Freeze-frame + caption box** | "Bunty. Wrong spot. Again." |
| **Split / sliding panels** | the 3 locations sliding in as comic panels, each a playing clip |
| **Inset panel reaction** | Raju's annoyed face in a corner panel while the phone buzzes |
| **DM bubbles that slap in** | real-looking messages ("Where are you??", "Menu?", "Can I order for 6?", "bhaiya location pls") |
| **Sunburst backgrounds for app beats** | yellow rays (story beats), blue rays (showcase); the real phone UI sits on them |
| **Tiny cameo** | the pigeon pecking the QR as the truck drives off |
| **Chips that count** | "THEME 29 / 41", "TAPS TONIGHT", "Menu: 486 taps" |

## 4. Visual system (comic / halftone pop)
- Image prompt suffix: bold clean black ink outlines, flat cel colours, Ben-Day halftone shading, orange/yellow/sky-blue/cream
  palette, no text, no logos (letters and bubbles are added in code).
- Every story shot is an animated Kling 4.0 clip (no still panels); the app is crisp code-built UI inside a phone with an ink frame.
- **Captions:** a cream band at the bottom; narrator = yellow box, character lines = white speech chip with a name tag (BUNTY,
  RAJU); 3–4 words per chunk, timed from the real voice.
- The real QR is tracked onto the blank sticker in every shot where it's readable.

## 5. Voice cast (multi-voice dialogue)
- 3 voices: a narrator plus two characters, contrasting (young female narrator · warm mature male lead · young high-energy sidekick).
- **Narrator that landed:** **Monika Sogam - Deep and Natural** (`2zRM7PkgwBPiau2jvVXc`) on **eleven_multilingual_v2**, stability .35 /
  similarity .9 / style .65 / speaker boost. The first pick, Noor on eleven_v3 dialogue, drifted British and read flat (user
  complaint). **Indian-accent voices → multilingual v2 expressive**, and **always audition 3 one-line samples by ear** before a full VO.
- Character lines: short, punchy, Hinglish where natural ("Arre… where's the truck?", "every day, bhai!", "One sticker. Done.").
- **Time the picture to the voice:** each line is one continuous take; captions, stamps, rewrites and SFX read a voice-anchor table.
  Never stretch a new voice into an old voice's cues.

## 6. Structure + timing of the benchmark (72.6 s)
| Beat | Time | Content |
|---|---|---|
| Hook | 0–7 | crowd at the truck, QR visible, map pins, the question |
| Spots | 8–12 | three sliding panels: college gate / office park / night market |
| Gag | 13–20 | Bunty at the empty gate, tumbleweed, freeze-frame caption |
| Pain | 21–29 | phone buzzing beside momos, DM bubbles, Raju inset, BZZT! |
| Turn | 29–34 | Raju slaps the QR on (SLAP! DONE ✓), "One sticker. Done." |
| Scan → page | 35–44 | customer scans, dive into the real Link in Bio page on a sunburst; blocks POP in; clock 5:59 → 6:00 |
| Edit | 45–49 | next morning, new spot, pin rewrites, SAME QR! |
| Payoff | 50–54 | Bunty first in line, WOO-HOO! |
| Proof | 55–59 | TAPS TONIGHT panel over the cheering crowd, POW! on "Menu: 486 taps" |
| Showcase | 60–65 | THEME n/41 re-skins, block picker, QR, own domain |
| CTA | 66–72.6 | truck drives into the sunset, phone with logo + lnkutm.me/you + "Claim your name" press |

## 7. How to reuse it for another business
Swap the person, the physical problem and the anchor object; keep the shape: **hook-question with the anchor on screen → meet
the person → running gag → pain → the anchor arrives (the product) → real-app results → next-day proof → gag payoff → proof
number → product showcase → CTA on a moving shot.** Ask the user for a look (comic, stylised 3D, anime, claymation, painted
realism), orientation, voice cast and credits tier first (Higgsfield yes/no + a credits table), then write a one-shot brief like
the momo one.
