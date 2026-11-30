"""Generate all narrator lines with one voice (eleven_multilingual_v2, expressive), with-timestamps, whisper-verified
(retake up to 3x per line). Usage: narr_gen.py <voice_id> <outdir_name>"""
import sys, os, json, re, base64, pathlib, urllib.request, difflib, subprocess
os.environ["HF_HOME"] = r"E:\video studio and claude work\tools\models\huggingface"
from faster_whisper import WhisperModel
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
VID, OUT = sys.argv[1], W / "audio" / sys.argv[2]; OUT.mkdir(exist_ok=True)
KEY = [l.split("=", 1)[1].strip() for l in open(r"E:\video studio and claude work\.env", encoding="utf-8") if l.startswith("ELEVENLABS_API_KEY=")][0]
VS = {"stability": 0.35, "similarity_boost": 0.9, "style": 0.65, "use_speaker_boost": True}
txt = open(W / "src" / "vo_gen.py", encoding="utf-8").read()
LINES = eval(re.search(r"LINES = (\[.*?\n\])", txt, re.S).group(1), {"NOOR": "NOOR", "RAJU": "RAJU", "BUNTY": "BUNTY"})
def norm(s):
    s = s.lower().replace("-", " ").replace("linkutm", "link utm").replace("…", " ")
    s = re.sub(r"(\d)[,\s](\d{3})", r"\1\2", s); s = s.replace("2000", "two thousand").replace("41", "forty one")
    s = re.sub(r"\b6\b", "six", s); s = re.sub(r"\b1\b", "one", s)
    s = re.sub(r"[^a-z ]", "", s); return re.sub(r"\bu t m\b", "utm", s).split()
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=12)
for li, (spk, line) in enumerate(LINES):
    if spk != "NOOR" or (OUT / f"L{li:02d}.json").exists(): continue
    script = re.sub(r"\[[^\]]*\]\s*", "", line).replace("link-U-T-M", "link U-T-M")
    variants = [script, script.replace("One link", "One... link")]
    best = None
    for k in range(3):
        text = variants[min(k, len(variants) - 1)] if li == 15 else script
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VID}/with-timestamps?output_format=mp3_44100_192",
                                     data=json.dumps({"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": VS}).encode(),
                                     headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        mp3 = OUT / f"L{li:02d}_t{k}.mp3"; mp3.write_bytes(base64.b64decode(r.pop("audio_base64")))
        segs, _ = m.transcribe(str(mp3), language="en", condition_on_previous_text=False)
        heard = " ".join(s.text for s in segs)
        ratio = difflib.SequenceMatcher(None, norm(heard), norm(script)).ratio()
        print(f"L{li+1:02d} try{k} {ratio:.2f} {heard.strip()}", flush=True)
        if best is None or ratio > best[0]: best = (ratio, mp3, r)
        if ratio >= 0.97: break
    best[1].replace(OUT / f"L{li:02d}.mp3"); json.dump(best[2], open(OUT / f"L{li:02d}.json", "w"))
    if best[0] < 0.97: print(f"   !! L{li+1:02d} best only {best[0]:.2f}")
