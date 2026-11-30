"""Noor v2 lines as CONTINUOUS natural takes (no per-chunk splitting), each starting at its old line start; only if a line
would run into the next line is the whole line sped up uniformly (<= 1.15x). Raju/Bunty untouched (from vo_v3.wav).
Writes audio/vo.wav and audio/vo_words.json (Noor word times from the ElevenLabs character alignment)."""
import json, re, pathlib, subprocess, shutil
import numpy as np
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic"); A = W / "audio"; N = A / "narr_monika"
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"; SR = 44100
txt = open(W / "src" / "vo_gen.py", encoding="utf-8").read()
LINES = eval(re.search(r"LINES = (\[.*?\n\])", txt, re.S).group(1), {"NOOR": "NOOR", "RAJU": "RAJU", "BUNTY": "BUNTY"})
if not (A / "vo_words_v3.json").exists(): shutil.copy(A / "vo_words.json", A / "vo_words_v3.json")
words_old = json.load(open(A / "vo_words_v3.json"))
ld = lambda p: np.frombuffer(subprocess.run([FF, "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
old = ld(A / "vo_v3.wav")
out = np.zeros(len(old) + SR * 4, np.float32)
NUM = {"2000": "two thousand", "41": "forty one", "6": "six", "1": "one"}
def toks(s):
    s = s.lower().replace("-", " ").replace("…", " ").replace("link u t m", "linkutm")
    s = re.sub(r"\d+", lambda m: NUM.get(m.group(0), m.group(0)), s)
    return re.sub(r"[^a-z0-9 ]", " ", s).split()
starts = {li: [w for w in words_old if w["line"] == li][0]["t0"] for li in range(16)}
ends = {li: [w for w in words_old if w["line"] == li][-1]["t1"] for li in range(16)}
starts.update({9: 34.74, 10: 45.00, 14: 59.00, 15: 65.30})      # 9 starts after Raju's "Done." (ends 34.65)      # free space around the two long lines
new_words, report = [], []
fade = int(0.01 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
for li, (spk, line) in enumerate(LINES):
    if spk != "NOOR":                                   # copy Raju/Bunty exactly
        a, b = max(0, int((starts[li] - 0.25) * SR)), int((ends[li] + 0.35) * SR)
        out[a:b] = old[a:b]
        new_words += [w for w in words_old if w["line"] == li]; continue
    r = json.load(open(N / f"L{li:02d}.json")); al = r["alignment"]
    ch, cs, ce = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    full = "".join(ch); seg = ld(N / f"L{li:02d}.mp3")
    # trim leading/trailing silence from the alignment
    first = next(i for i, c in enumerate(ch) if c.strip()); last = max(i for i, c in enumerate(ch) if c.strip())
    t_in, t_out = max(0, cs[first] - 0.04), ce[last] + 0.12
    seg = seg[int(t_in * SR):int(t_out * SR)].copy()
    t0 = starts[li]
    nxt = starts[li + 1] if li < 15 else 99
    room = nxt - 0.12 - t0
    tempo = max(1.0, min(1.15, (len(seg) / SR) / room)) if room > 0 else 1.0
    if tempo > 1.001:
        seg = np.frombuffer(subprocess.run([FF, "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={tempo:.4f}",
                                            "-f", "f32le", "-"], input=seg.tobytes(), capture_output=True).stdout, np.float32).copy()
    seg[:fade] *= ramp; seg[-fade:] *= ramp[::-1]
    i0 = int(t0 * SR); out[i0:i0 + len(seg)] += seg
    end = t0 + len(seg) / SR
    report.append(f"L{li+1:02d} start {t0:6.2f} dur {len(seg)/SR:5.2f} (old {ends[li]-t0:5.2f}) tempo x{tempo:.2f} end {end:6.2f} next {nxt:6.2f}{'  !! OVERLAP' if end > nxt else ''}")
    # word times: spoken words in the TTS text -> script tokens
    pos = 0; spoken = []
    for wd in re.findall(r"\S+", full):
        i = full.find(wd, pos); j = i + len(wd); pos = j
        k0 = i; k1 = j - 1
        while k0 < j and not ch[k0].strip(): k0 += 1
        spoken.append((wd, (cs[k0] - t_in) / tempo + t0, (ce[k1] - t_in) / tempo + t0))
    script = re.sub(r"\[[^\]]*\]\s*", "", line)
    ex = []
    for wd, a, b in spoken:
        for tk in toks(wd): ex.append((tk, a, b))
    st = toks(script)
    # align script tokens to spoken tokens in order (they should be identical apart from "..." pauses)
    k = 0
    for tk in st:
        while k < len(ex) and ex[k][0] != tk and not (tk == "linkutm" and ex[k][0] == "link"): k += 1
        if k < len(ex):
            a, b = ex[k][1], ex[k][2]
            if tk == "linkutm" and k + 1 < len(ex) and ex[k + 1][0] in ("u", "utm", "t", "m"):
                while k + 1 < len(ex) and ex[k + 1][0] in ("u", "t", "m", "utm"): k += 1; b = ex[k][2]
            new_words.append({"line": li, "spk": spk, "tok": tk, "t0": a, "t1": b}); k += 1
        else:
            new_words.append({"line": li, "spk": spk, "tok": tk, "t0": new_words[-1]["t1"], "t1": new_words[-1]["t1"] + 0.2}); report.append(f"   ? {tk} unmatched")
out = out[:int((max(w["t1"] for w in new_words) + 1.0) * SR)]
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", str(A / "vo.wav")], input=out.tobytes(), check=True)
new_words.sort(key=lambda w: (w["line"], w["t0"]))
json.dump(new_words, open(A / "vo_words.json", "w"), indent=0)
print("\n".join(report))
