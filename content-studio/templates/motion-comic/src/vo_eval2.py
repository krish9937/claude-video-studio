"""§5 protocol via GLOBAL script<->whisper word alignment (independent of ElevenLabs segment times).
Usage: vo_eval2.py <take_no>  -> prints per-line verdicts, writes take<N>_lines.json (line start/end from the audio)"""
import json, sys, re, difflib, pathlib, subprocess, os
import numpy as np
os.environ["HF_HOME"] = r"E:\video studio and claude work\tools\models\huggingface"
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
FFM = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
take = sys.argv[1]
txt = open(W / "src" / "vo_gen.py", encoding="utf-8").read()
LINES = eval(re.search(r"LINES = (\[.*?\n\])", txt, re.S).group(1), {"NOOR": "NOOR", "RAJU": "RAJU", "BUNTY": "BUNTY"})
TAGW = {"curious", "warm", "laughing", "confused", "amused", "sighs", "sigh", "exasperated", "lightbulb", "proud", "bright",
        "relieved", "triumphant", "delighted", "excited", "confident", "smiling"}
NUM = {"2000": "two thousand", "41": "forty one", "6": "six", "1": "one"}
def toks(s):
    s = s.lower().replace("-", " ").replace("…", " ").replace("link u t m", "linkutm")
    s = re.sub(r"(\d)[\s,\u00a0\u202f](\d{3})", r"\1\2", s)
    s = re.sub(r"\d+", lambda m: NUM.get(m.group(0), m.group(0)), s)
    return re.sub(r"[^a-z0-9 ]", " ", s).split()

a = np.frombuffer(subprocess.run([FFM, "-v", "error", "-i", str(W / "audio" / f"take{take}.mp3"), "-ac", "1", "-ar", "16000",
                                  "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
cache = W / "audio" / f"take{take}_wwords.json"
if cache.exists():
    words = json.load(open(cache))
else:
    from faster_whisper import WhisperModel
    m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=12)
    segs, _ = m.transcribe(a, language="en", word_timestamps=True, vad_filter=False, beam_size=5, condition_on_previous_text=False,
                           initial_prompt="Raju, Bunty, momo truck, Arre, bhai, Link in Bio, linkutm, WhatsApp, QR code.")
    words = [(w.start, w.end, w.word.strip(), w.probability) for s in segs for w in s.words]
    json.dump(words, open(cache, "w"))
# expand whisper words into normalized tokens (keep index of source word)
H = []
for wi, w in enumerate(words):
    for t in toks(w[2]): H.append((t, wi))
S = []
for li, (spk, line) in enumerate(LINES):
    for t in toks(re.sub(r"\[[^\]]*\]", "", line)): S.append((t, li))
sm = difflib.SequenceMatcher(None, [x[0] for x in S], [x[0] for x in H], autojunk=False)
s2h = {}
for blk in sm.get_matching_blocks():
    for k in range(blk.size): s2h[blk.a + k] = blk.b + k

def f0_track(x, sr=16000):
    hop, win = 160, 640; out = []
    for i in range(0, len(x) - win, hop):
        fr = x[i:i + win] - x[i:i + win].mean()
        if np.sqrt((fr ** 2).mean()) < 0.01: continue
        ac = np.correlate(fr, fr, "full")[win - 1:]
        lo, hi = sr // 400, sr // 70
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] > 0.45 * ac[0]: out.append(sr / k)
    return np.array(out)

res, per_spk, ok_all = [], {}, True
for li, (spk, line) in enumerate(LINES):
    idx = [i for i, x in enumerate(S) if x[1] == li]
    hit = [s2h[i] for i in idx if i in s2h]
    ratio = len(hit) / len(idx)
    fails = []
    if not hit:
        res.append({"line": li, "spk": spk, "ok": False}); print(f"{li+1:2d} {spk} MISSING"); ok_all = False; continue
    h0, h1 = min(hit), max(hit)
    w0, w1 = H[h0][1], H[h1][1]
    t0, t1 = words[w0][0], words[w1][1]
    span_words = words[w0:w1 + 1]
    extra = [H[j][0] for j in range(h0, h1 + 1) if j not in hit]
    tag_read = [t for t in extra if t in TAGW]
    lowp = [w[2] for w in span_words if w[3] < 0.3]
    wps = len(idx) / max(0.1, t1 - t0)
    f0 = f0_track(a[int(t0 * 16000):int(t1 * 16000)])
    med = float(np.median(f0)) if len(f0) else 0
    rng = float(12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10))) if len(f0) > 10 else 0
    per_spk.setdefault(spk, []).append(med)
    if ratio < 0.97: fails.append(f"match {ratio:.2f}")
    if extra: fails.append(f"extra {extra}")
    if tag_read: fails.append(f"TAG READ {tag_read}")
    if lowp: fails.append(f"lowprob {lowp}")
    if not (1.8 <= wps <= 3.4): fails.append(f"wps {wps:.2f}")
    if spk == "NOOR" and li in (0, 13, 14, 15) and rng < 5: fails.append(f"flat {rng:.1f}st")
    ok = not fails
    ok_all &= ok
    tokt = []
    for i in idx:
        if i in s2h: wi = H[s2h[i]][1]; tokt.append([S[i][0], words[wi][0], words[wi][1]])
        else: tokt.append([S[i][0], None, None])
    res.append({"line": li, "spk": spk, "t0": t0, "t1": t1, "ratio": ratio, "wps": wps, "f0": med, "rng": rng, "fails": fails, "ok": ok,
                "words": [[w[0], w[1], w[2]] for w in span_words], "tok": tokt})
    print(f"{li+1:2d} {spk:5s} {t0:6.2f}-{t1:6.2f} match={ratio:.2f} wps={wps:.2f} f0={med:4.0f} rng={rng:4.1f} {'ok' if ok else 'FAIL ' + '; '.join(fails)}")
for spk, meds in per_spk.items():
    meds = [x for x in meds if x > 0]
    st = 12 * np.log2(max(meds) / min(meds))
    print(f"{spk}: F0 spread {st:.1f} st {'DRIFT' if st > 4 else 'ok'}")
json.dump(res, open(W / "audio" / f"take{take}_lines.json", "w"), indent=0)
print("TAKE", take, "PASS" if ok_all else "FAIL")
