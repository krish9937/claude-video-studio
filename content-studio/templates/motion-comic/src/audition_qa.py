import os, re, glob, difflib, subprocess
import numpy as np
os.environ["HF_HOME"] = r"E:\video studio and claude work\tools\models\huggingface"
from faster_whisper import WhisperModel
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
SCRIPT = ("this momo truck changes location every single day so how do two thousand people still find it and this is bunty bunty is always "
          "at yesterdays spot one link for everything you do link in bio by link utm claim your name").split()
TAGS = {"curious", "laughing", "amused", "confident", "smiling"}
def norm(s):
    s = s.lower().replace("-", " ").replace("linkutm", "link utm")
    s = re.sub(r"(\d)[,\s](\d{3})", r"\1\2", s).replace("2000", "two thousand")
    s = re.sub(r"[^a-z ]", "", s)
    return re.sub(r"\bu t m\b", "utm", s).split()
def f0(x, sr=16000):
    out = []
    for i in range(0, len(x) - 640, 160):
        fr = x[i:i + 640] - x[i:i + 640].mean()
        if np.sqrt((fr ** 2).mean()) < 0.01: continue
        ac = np.correlate(fr, fr, "full")[639:]; k = 40 + np.argmax(ac[40:229])
        if ac[k] > 0.45 * ac[0]: out.append(sr / k)
    return np.array(out)
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=12)
for p in sorted(glob.glob(r"E:\video studio and claude work\work\momo-comic\audio\audition\*.mp3")):
    a = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, language="en", condition_on_previous_text=False)
    heard = " ".join(s.text for s in segs); h = norm(heard)
    r = difflib.SequenceMatcher(None, h, SCRIPT).ratio()
    tr = [w for w in h if w in TAGS]
    f = f0(a); rng = 12 * np.log2(np.percentile(f, 90) / np.percentile(f, 10)) if len(f) > 20 else 0
    print(f"{os.path.basename(p):24s} dur {len(a)/16000:5.1f}s  words {r:.2f}  pitch-range {rng:4.1f} st{'  TAG READ ' + str(tr) if tr else ''}{'' if r >= 0.95 else '  | ' + heard.strip()[:120]}")
