"""List popular Indian-accent female English voices from the ElevenLabs shared library."""
import json, urllib.request, urllib.parse
KEY = [l.split("=", 1)[1].strip() for l in open(r"E:\video studio and claude work\.env", encoding="utf-8") if l.startswith("ELEVENLABS_API_KEY=")][0]
seen = {}
for q in ({"accent": "indian"}, {"accent": "indian", "search": "storyteller"}, {"accent": "indian", "search": "expressive"},
          {"accent": "indian", "search": "young"}, {"accent": "indian", "search": "narration"}):
    p = {"gender": "female", "language": "en", "page_size": 40, "sort": "usage_character_count_1y", **q}
    req = urllib.request.Request("https://api.elevenlabs.io/v1/shared-voices?" + urllib.parse.urlencode(p), headers={"xi-api-key": KEY})
    for v in json.loads(urllib.request.urlopen(req, timeout=60).read()).get("voices", []):
        seen[v["voice_id"]] = v
rows = sorted(seen.values(), key=lambda v: -(v.get("usage_character_count_1y") or 0))
for v in rows[:30]:
    print(f"{v['voice_id']} | {v['name'][:48]:48s} | {v.get('age','')[:11]:11s} | {v.get('descriptive','')[:12]:12s} | {v.get('use_case','')[:16]:16s} | use1y={v.get('usage_character_count_1y',0):>11,} | {(v.get('description') or '')[:90]}")
