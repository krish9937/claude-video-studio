"""Is the old v3 Noor still in the new vo.wav? Per Noor line: correlation of new vs old, and old-signal energy left."""
import json, re, subprocess, numpy as np
A = r"E:\video studio and claude work\work\momo-comic\audio"; FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"; SR = 16000
ld = lambda p: np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
old, new = ld(A + r"\vo_v3.wav"), ld(A + r"\vo.wav")
n = min(len(old), len(new)); old, new = old[:n], new[:n]
words = json.load(open(A + r"\vo_words.json"))
for li in sorted({w["line"] for w in words}):
    lt = [w for w in words if w["line"] == li]
    a, b = int(lt[0]["t0"] * SR), int(lt[-1]["t1"] * SR)
    o, x = old[a:b], new[a:b]
    c = float(np.dot(o, x) / (np.linalg.norm(o) * np.linalg.norm(x) + 1e-9))
    print(f"L{li+1:02d} {lt[0]['spk']:5s} {lt[0]['t0']:6.2f}-{lt[-1]['t1']:6.2f} corr(old,new)={c:+.2f}")
# where is old speech energy NOT covered by a Noor line window?
e = lambda s: 20 * np.log10(np.sqrt((s ** 2).mean()) + 1e-9)
print("total samples", n / SR)
