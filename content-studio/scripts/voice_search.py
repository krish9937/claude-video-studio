"""voice_search.py - search the ElevenLabs shared-voice library per ROLE (no characters spent). See references/voice-casting.md.
Edit ROLES (filters: gender, accent, age, language, use_cases, descriptives); run: python voice_search.py [2]"""
import json, urllib.request, urllib.parse
KEY = [l.split("=", 1)[1].strip() for l in open(r"E:\video studio and claude work\.env", encoding="utf-8") if l.startswith("ELEVENLABS_API_KEY=")][0]
ROLES2 = {
    "narr_f_upbeat": dict(gender="female", language="en", age="young", descriptives="upbeat", use_cases="social_media"),
    "narr_f_excited": dict(gender="female", language="en", age="young", descriptives="excited"),
    "narr_f_brit_upbeat": dict(gender="female", accent="british", language="en", descriptives="upbeat"),
    "it_young_m": dict(gender="male", accent="british", age="young", language="en", use_cases="characters_animation"),
    "it_young_conv": dict(gender="male", accent="british", age="young", language="en", use_cases="conversational"),
}
import sys
ROLES = ROLES2 if "2" in sys.argv else {
    "narrator_m": dict(gender="male", accent="british", language="en", use_cases="narrative_story"),
    "narrator_f": dict(gender="female", accent="british", language="en", use_cases="narrative_story"),
    "emma": dict(gender="female", accent="british", age="young", language="en", use_cases="conversational"),
    "emma_char": dict(gender="female", accent="british", age="young", language="en", use_cases="characters_animation"),
    "dave": dict(gender="male", accent="british", age="middle_aged", language="en", use_cases="conversational"),
    "dave_char": dict(gender="male", accent="british", age="middle_aged", language="en", use_cases="characters_animation"),
    "german": dict(gender="male", accent="german", language="en"),
}
for role, f in ROLES.items():
    q = dict(page_size=8, sort="usage_character_count_1y", **f)
    req = urllib.request.Request("https://api.elevenlabs.io/v1/shared-voices?" + urllib.parse.urlencode(q), headers={"xi-api-key": KEY})
    try: vs = json.load(urllib.request.urlopen(req, timeout=60)).get("voices", [])
    except Exception as e: print(role, "ERR", e); continue
    print(f"\n== {role}")
    for v in vs:
        print(f"  {v['voice_id']} | {v['name'][:40]:40s} | {v.get('age')} | {v.get('descriptive','')} | {(v.get('description') or '')[:90]}")
