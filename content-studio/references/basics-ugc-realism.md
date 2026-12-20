<!-- freshness: verified=2026-12-14 ttl=120 topic=basics-ugc-realism -->
# UGC realism basics (learned 2026-12-14 from the `ai-ugc` skill)

Source: `Downloads\ai-ugc-skill.zip`. Their goal: AI people who look and sound like real creators filming themselves on a
phone (VidLab 1.5 + ElevenLabs speech-to-speech + Kling Motion Control, ~$4-5.60 per 45 s video). Every number below was
measured on 13 real iPhone front-camera TikToks (330K-5.7M views).

**Our stance (2026-12-14):** a fake AI creator is a PAID-AI route and only on the user's explicit request; platforms
require AI labels and it risks brand trust. The measurements and finishing rules are useful for EVERY talking video
(user's own recordings, founder reels, TTS voiceovers) and most of them are native and free. **Always ask the user
which parts to use** (see SKILL.md 0d "Tool menu").

## 1. What real creators measure like (targets)
| | real (min / median / max) |
|---|---|
| words per minute | 175 / 257 / 299 (first 12 s: 188 / 238 / 299) |
| syllables per second | 3.7 / 4.9 / 6.5 |
| pause at a comma | ~0.11 s; sentence end ~0.22 s (0.10-0.63); inside a phrase ~0.06 s |
| longest pause in first 12 s | ~0.40 s |
| first word starts | ~0.14 s (no settling in) |
| video ends after last word | ~0.17 s |
| jump cuts per 10 s | 1.3-2.7 (that is HOW the pauses got short) |
| pitch range (music removed) | 4.9 / 6.8 / 10.1 semitones |
| stressed vs unstressed syllables | +13.5 dB |
| um / uh | zero |
| blinks per minute | 4 / 28 / 60 |
| head tilt spread | 1.2 / 3.4 / 8.1 deg |
| nods per 10 s | 9-14 |
| big expression changes | ~0.54 per second (one every ~2 s) |

Plain rules:
1. Fast (~250 wpm). Small words ~0.10 s, content words ~0.23 s.
2. Sentences run into each other. One slightly longer breath every 6-10 s.
3. First word out by ~0.15 s; video ends ~0.2 s after the last word.
4. Never digital silence: a faint steady noise floor under the voice.
5. "And" is the top sentence opener; "literally", "just", "like" appear in most videos.

## 2. How emphasis really works
- **Key topic words are stressed by LOUDNESS (+3.9 dB), not pitch.** Emotional words: louder + the biggest nods.
  CTA words (share, send, app): the loudest, pitch falls inside the word. Numbers: clear, most head movement.
- **Statements fall**: the last word of a sentence sits ~2.1 semitones UNDER its phrase (70 % of real sentence ends).
- **The face stays calm, the voice carries the emphasis.** Brows barely move. The mouth opens wide only on stressed
  words, stays small on small words. AI faces change 2.5-5x too often.

## 3. Script + voice direction rules (apply to ElevenLabs / Gemini TTS / AI video prompts)
- **Real full stops, never commas as sentence breaks**: comma-breaks made the voice rise like a question in 89 % of takes.
- Direct key words "louder" (NOT "higher"), runs of small words "quick / fast and flat", sentence ends "falls / settles
  low", at most ONE "slows on ..." per 10 s.
- **Never direct the voice "calm", "soft", "under-acted"**: it went flat and mumbly. Emphatic voice, calm face.
- Cut CTA filler ("hit like and share", "the algorithm", "lock in") and warm sign-offs: they cause head tilts + smiles.
- Spell for the voice: acronyms as letters ("U G C", matches our "G A 4" rule), numbers as words, American spelling, no
  quote marks inside a line.
- For AI video prompts: never write "tilt" / "lean" (3x too big) except "no tilting or leaning"; never ask for a smile on
  a word (head tilts 4/4); no brow lifts; no props in the frame (a book got "mounted" and stayed in every take).
- Per 10 s clip: 22-38 words (39+ gets cut off, <22 sounds halting).
- Check sentence ends after generation: end-word pitch vs its phrase; a rise above +0.5 st on a statement = redo that take.
  Speech-to-speech at stability 0 flipped falls to rises in 6 of 20 runs: re-run that take.

## 4. The edit (native: ffmpeg + faster-whisper word times)
- Cut pauses to: sentence 0.22 s, comma 0.12 s, in-phrase 0.08 s. Budget ~2.3 jump cuts per 10 s (clip joins counted);
  more reads as "edited". Put each cut where the frames before/after look most alike.
- Speed 1.00-1.20x toward ~245 wpm, picture and sound together, every piece a whole number of frames (no drift).
- Start 0.10 s before the first word, end 0.25 s after the last. 8-10 ms audio fades at every cut.
- Works the same on the user's own founder recordings (our autocut.py + these numbers).

## 5. Sound finish (native)
- **Dry chain for generated/clean voice**: 90 Hz high-pass, +1.5 dB presence ~2.5-5 kHz, **NO compressor** (it flattened
  stress by 1.4-5.4 dB), **NO reverb, NO room tone** ("sounds like it's in a room" was the top complaint). -14 LUFS,
  true peak -1.5 dB. (User's OWN mic recordings keep our leveling chain: gate + comp + loudnorm to -16, see
  feedback_user_voice_level; the no-compressor rule is for TTS / generated voice.)
- Phone-mic model (optional): steady pink noise 57 dB under speech, HP 80 Hz, +1.5 dB @ 5 kHz, -2 dB shelf above 7 kHz,
  LP 12 kHz, very slow gain riding (1.2 s window, max +-2.5 dB). Zero-phase filters so peaks are not shaved.
- Music under talking: ~17 dB below the voice, ducked; also deliver a no-music version for in-app sounds.
- **Measure pitch on the VOICE STEM only** (with music under it the tracker followed the music: fake "18 semitones").

## 6. "Filmed on an iPhone" look (native ffmpeg/Python, run ONCE over the finished frame)
Their values, in camera order (rebuild in ffmpeg/OpenCV when the user wants a phone/UGC look):
1. Upscale Lanczos to 1080x1920 + luma-only unsharp (sigma ~1.1, amount 1.0) with coring, no halo. No AI upscaler.
2. Lens: barrel k1 0.012 + 1.6 % zoom.
3. Hand-held micro-motion: ~0.75 px typical, max 2.2 px (slow 0.15 Hz drift + 0.3-1.2 Hz sway + tiny 5-9 Hz tremor,
   roll 0.02 deg), seeded. Tripod = 0.
4. Vignette 7 % (corners x0.93).
5. Smart-HDR tone: lifted shadows, soft highlight shoulder above 0.86, local contrast x1.45.
6. Colour: R x1.01, B x0.99, saturation x1.08, skin a little redder (Cr x1.08, Cb x0.94), deep shadows 35 % less saturated.
7. Phone edge sharpening (sigma 1.5, amount 0.85, edges only - the 1-2 px phone halo).
8. Grain heavier in shadows (2.6/255 at black -> 0.55 at white), slightly soft, partly carried frame to frame;
   chroma noise 0.7/255.
9. HEVC 7 Mbps "camera" encode, then delivery H.264 9 Mbps, 1080x1920, 30 fps, BT.709, AAC 48 kHz.
- **Run it ONCE over everything** (hook text, cards, app demo included); twice doubles grain + halo.
- Conflict note: our "sharper quality" + "no colour grade" rules win for brand/product reels; use the phone look only when
  the user picks a UGC / phone-native style.

## 7. Hooks and posts (from 644 reaction-hook posts)
- Reaction hook video: ~2.9 s silent reaction + caption hook, hard cut to the REAL app recording for 6-7 s, one short
  line under it ("it's called <app>"). Shock face safest, confused second.
- Hook text 6-10 words, ONE capitalised punch word ("I could literally KISS whoever showed me this app"). Full ALL CAPS
  and "POV:" did not work. "<N> YEARS and nobody told me" is the biggest shape. Say the surprising mechanism out loud.
  Calm testimony lines flop.
- Caption bar: white text on see-through black full-width bar, text x 120-960, bar y 230-1500, never over the face.
- The product shown is always the real released build, never a mock, no untrue claims.
- Music: the drop lands on the cut; -14 LUFS, TP < -1.5 dB, 0.3 s fade; deliver a silent version too.

## 8. Personas (PAID AI route only, only when the user asks)
- Looks AI when the prompt says: glam makeup, glowing skin, glossy parted lips, voluminous, cropped tops, posed tilts,
  golden/coloured light. Looks real: exact ordinary age, laugh lines, unretouched skin with pores, plain loose tee,
  messy lived-in room, flat daylight, head straight, closed-mouth smile.
- Best start frame: a real creator's frame 0 with only the person swapped (real room/light/lens).
- Character sheet (6 views on grey) as the reference for every later shot so the face does not drift.
- Reactions: Kling Motion Control driven by a real clip; men only with male drivers; hair worn down; expect ~27 % rejects.
- Never copy a real person's face or outfit. Our B2B rule still bans cartoon presenters; personas are UGC/consumer only.

## 9. Report like they do
You cannot hear or watch: never say it "sounds good" / "looks real". Report what you MEASURED (wpm, first word, jump cuts
per 10 s, sentence-end pitch vs phrase, loudness, pitch range on the voice stem, blinks/tilt if measured).

## Conflicts with our rules (SKILL 8a wins)
- Grade: their iPhone look is "slightly warm" (R x1.01, skin redder). Our Grade rule = neutral/cool, never yellow/warm.
  If the user picks the phone look, drop the warm white balance and keep the rest.
- Resolution: their 1080x1920@30 delivery is for UGC only; our reels default to what 8a "Resolution" says (ask).
- Voice processing: their no-compressor rule is for TTS/generated voice; user-recorded voice keeps the 8a Loudness chain.
- Music under voice: they use ~17 dB under; ours is ~19 dB ("very low").
