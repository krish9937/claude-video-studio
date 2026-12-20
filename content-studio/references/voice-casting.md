<!-- freshness: verified=2026-12-10 ttl=120 topic=voice-casting -->
# Voice casting: how to get expressive voices the user loves (2026-12-10)

Source: linkutm "Scan for support" reel. The user had complained before about flat narration ("no emotion", "why no
expression?", a British drift on an Indian voice). This process produced a narrator they "really liked… better than last
time". **Use it for any expressive, story-led or multi-character voiceover.** Scripts: `scripts/voice_search.py`,
`scripts/voice_audition_eval.py`.

## 1. Cast by ROLE, not "a narrator"
- Write the script first with a **CAST list**. Each character gets a one-line brief: age, accent, arc (e.g. "tired →
  horrified → relieved").
- The user picked **a different voice for every role**: lively female narrator, posh-chatty office worker, cheeky IT guy,
  comic German man. Distinct timbres make a story easy to follow with no on-screen names.

## 2. Search the shared library per role (free, no characters spent)
- `GET /v1/shared-voices` with filters: `gender`, `accent`, `age`, `language=en`, `use_cases`
  (`narrative_story`, `conversational`, `characters_animation`, `social_media`), `descriptives`
  (`upbeat`, `excited`…) and `sort=usage_character_count_1y`.
- Use **two or three filter sets per role**. For example, "british + young + conversational" and "british + young +
  characters_animation" surface different people.
- Shared voice IDs work directly in TTS. There's no need to add them to the library first.

## 3. Audition on the REAL lines, 3–6 candidates per role
- Every candidate reads **that role's actual lines** from the script, not the voice's preview text and not a generic sentence.
  Previews hide how a voice handles your comedy and your brand name.
- Model **`eleven_v3`, stability 0.0 (Creative)**, with **inline emotion tags on every sentence**:
  - `[playful, bright]`, `[giggles]`, `[amused]`, `[teasing]`, `[warm, leaning in]`, `[happy, confident]`, `[cheerful]`
  - for characters: `[sighs, tired]`, `[horrified whisper]`, `[deadpan]`, `[weary sigh]`, `[sarcastic]`, `[relieved laugh]`
- Write the line so the emotion has somewhere to go:
  - comic beats ("…and got an adult website!" after a pause)
  - short sentences
  - spoken-style openers ("Okay, this actually happened this week.")
  - a name the voice can play with ("And Heinz? Same thing.")
- Spell brand names phonetically in TTS text only: "link U-T-M".
- Indian-accent voices: use `eleven_multilingual_v2` (stability .35 / similarity .9 / style .65 / speaker boost) instead, or v3 with stability 0 and an accent tag.
- Add a **Gemini TTS** row (`gemini-3.8-flash-tts`, voices Leda / Zephyr / Laomedeia / Aoede) with an AUDIO PROFILE plus
  DIRECTOR'S NOTES prompt as a contrast. Gemini gave the tightest timing, but the user still chose ElevenLabs v3 for expression.

## 4. Numeric pre-check before the user listens
`voice_audition_eval.py`, which uses faster-whisper large-v3-turbo on CPU:
- **word match** against the line with tags stripped
- **tags read aloud** (flag any take that says "sighs")
- **duration**
- **pitch range in semitones** (5th to 95th percentile of an autocorrelation F0), the expressiveness proxy:
  - < 11 st = flat
  - 13–16 st = lively narrator
  - 22–28 st = big character reads

The numbers only shortlist. **The user picks by ear.** Present a table: file, voice, words ✓/⚠, length, pitch range, a one-line note, and my pick.

## 5. Two short rounds beat one long one
- Round 1 is a broad casting. Then the user redirects: "female, lively, a little happy" and "better IT guy".
- Round 2 rewrites the lines toward that brief (happier tags, a giggle beat, a funnier IT line) and adds new candidates.
- Keep the winners locked between rounds and re-audition only the open roles.

## 6. After the pick: production takes
- Generate **3 takes per role**, each role's lines in ONE take so the performance stays consistent. The audition take counts as take 0.
- Keep the best take **per line**, chosen by whisper match, mispronunciation and pitch range.
  Example: a winning voice said "officers" for "offices", so that line came from another take.
- Cut lines at energy silence with 10 ms fades, and place each line **whole** after the previous speaker's energy end + 0.1 s.
- Never compress pauses inside a line.
- Transcribe the assembled track and diff it against the script before any picture work.
