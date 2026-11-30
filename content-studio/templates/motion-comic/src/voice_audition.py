"""Narrator audition: same 3 lines, several Indian female voices x models. Output: audio/audition/<NN>_<voice>_<model>.mp3"""
import json, re, pathlib, urllib.request, subprocess, sys
OUT = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\audio\audition"); OUT.mkdir(parents=True, exist_ok=True)
env = {l.split("=", 1)[0]: l.split("=", 1)[1].strip() for l in open(r"E:\video studio and claude work\.env", encoding="utf-8") if "=" in l}
EK, GK = env["ELEVENLABS_API_KEY"], env.get("GEMINI_API_KEY")
PLAIN = ("This momo truck changes location every single day… so how do two thousand people still find it? "
         "And this is Bunty. Bunty is always at yesterday's spot. "
         "One link for everything you do. Link in Bio, by link U-T-M. Claim your name.")
TAGGED = ("[curious] This momo truck changes location every single day… so how do two thousand people still find it? "
          "[laughing] And this is Bunty. [amused] Bunty is always at yesterday's spot. "
          "[confident, smiling] One link for everything you do. Link in Bio, by link U-T-M. Claim your name.")
VOICES = [("anika", "ecp3DWciuUyW7BYM7II1"), ("tara", "P7vsEyTOpZ6YUTulin8m"), ("simran", "1ea3IFhmSWgw8sJkSvfJ"),
          ("tarini", "aAzJB4KWAzCZrJSxdt5x"), ("monika", "2zRM7PkgwBPiau2jvVXc"), ("ayesha", "0ZOhGcBopt9S6GBK8tnj")]
V2 = {"stability": 0.35, "similarity_boost": 0.9, "style": 0.65, "use_speaker_boost": True}
jobs, n = [], 1
for name, vid in VOICES:
    jobs.append((f"{n:02d}_{name}_v3", vid, "eleven_v3", TAGGED, {"stability": 0.0})); n += 1
    jobs.append((f"{n:02d}_{name}_v2", vid, "eleven_multilingual_v2", PLAIN, V2)); n += 1
for fn, vid, model, text, vs in jobs:
    if (OUT / f"{fn}.mp3").exists(): continue
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_192",
                                 data=json.dumps({"text": text, "model_id": model, "voice_settings": vs}).encode(),
                                 headers={"xi-api-key": EK, "Content-Type": "application/json"})
    try:
        (OUT / f"{fn}.mp3").write_bytes(urllib.request.urlopen(req, timeout=300).read()); print(fn, "ok", flush=True)
    except urllib.error.HTTPError as e:
        print(fn, "HTTP", e.code, e.read()[:160], flush=True)
# Gemini TTS take (bigger, director-controlled model), Indian English accent direction
if GK and not (OUT / f"{n:02d}_gemini_leda.mp3").exists():
    t = OUT / "_g.txt"; p = OUT / "_gp.txt"
    t.write_text(PLAIN.replace("link U-T-M", "linkutm (say: link U T M)").replace("linkutm (say: link U T M)", "link U-T-M"), encoding="utf-8")
    p.write_text("""# AUDIO PROFILE: a young Indian woman in Mumbai, early twenties, telling her best friend a funny story
She speaks Indian English with a natural, clearly Indian accent (never British or American).
### DIRECTOR'S NOTES
Style: playful, gossipy, warm and expressive; curious on the opening question, laughing on Bunty, confident and smiling on the last line.
Pacing: lively, natural breaths, no long pauses.
Read the transcript exactly once, word for word, and nothing else.""", encoding="utf-8")
    wav = OUT / "_gemini.wav"
    import os; os.environ["FFMPEG"] = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
    r = subprocess.run([sys.executable, r"E:\video studio and claude work\claude-video-studio\content-studio\scripts\gemini_tts.py", GK, str(t), str(wav), "Leda", str(p)], capture_output=True, text=True)
    if wav.exists():
        subprocess.run([os.environ["FFMPEG"], "-v", "error", "-y", "-i", str(wav), "-b:a", "192k", str(OUT / f"{n:02d}_gemini_leda.mp3")], check=True); print("gemini ok")
    else: print("gemini failed", r.stdout[-200:], r.stderr[-200:])
