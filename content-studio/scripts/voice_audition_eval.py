"""voice_audition_eval.py (references/voice-casting.md) - Whisper-check every audition take: word match vs the line (tags stripped), tags spoken aloud, duration, pitch range (st)."""
import os, re, json, difflib, pathlib, subprocess
import numpy as np
os.environ["HF_HOME"] = r"E:\video studio and claude work\tools\models\huggingface"
from faster_whisper import WhisperModel
import sys  # usage: voice_audition_eval.py <project_dir> [round]  -> reads <project>/audio/audition<round>/*.wav + audition<round>_lines.json {role: tagged text}
W = pathlib.Path(sys.argv[1]); R = sys.argv[2] if len(sys.argv) > 2 else ""; A = W / "audio" / ("audition" + R)
LINES = json.load(open(W / "audio" / f"audition{R}_lines.json"))
TAGWORDS = {"sighs", "pause", "whisper", "muttering", "horrified", "deadpan", "sarcastic", "intrigued", "storytelling", "ironic", "smiling", "giggles", "playful", "teasing", "cheerful", "amused"}
norm = lambda s: re.sub(r"[^a-z0-9' ]", " ", s.lower().replace("link u-t-m", "linkutm").replace("-", " ")).split()
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
def pitch_range(p):
    y = np.frombuffer(subprocess.run([r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe", "-v", "error", "-i", str(p), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    f0 = []
    for i in range(0, len(y) - 1024, 320):
        fr = y[i:i + 1024]
        if np.sqrt((fr ** 2).mean()) < 0.02: continue
        ac = np.correlate(fr, fr, "full")[1023:]; lo, hi = 16000 // 400, 16000 // 70
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > 0.4 * ac[0]: f0.append(16000 / k)
    f0 = np.array(f0)
    return 12 * np.log2(np.percentile(f0, 95) / np.percentile(f0, 5)) if len(f0) > 20 else 0
rows = []
for p in sorted(A.glob("*.wav")):
    role = p.stem.split("_")[0]
    ref = norm(re.sub(r"\[[^\]]*\]", " ", LINES[role]))
    seg, _ = m.transcribe(str(p), language="en", initial_prompt="linkutm, Xerox, ketchup")
    hyp_txt = " ".join(s.text for s in seg); hyp = norm(hyp_txt.replace("link UTM", "linkutm").replace("LinkUTM", "linkutm"))
    match = difflib.SequenceMatcher(None, ref, hyp).ratio()
    spoken_tags = sorted(set(hyp) & TAGWORDS - set(ref))
    dur = float(subprocess.run([r"E:\video studio and claude work\tools\ffmpeg\ffprobe.exe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                               capture_output=True, text=True).stdout)
    rows.append((p.stem, match, spoken_tags, dur, pitch_range(p), hyp_txt.strip()))
    print(f"{p.stem:26s} match {match:.3f}  dur {dur:5.1f}s  pitch {rows[-1][4]:4.1f} st  tags-spoken {spoken_tags}  | {hyp_txt.strip()[:110]}")
json.dump(rows, open(W / "audio" / f"audition{R}_eval.json", "w"), indent=1)
