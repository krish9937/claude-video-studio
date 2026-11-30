"""Caption chunks (script spelling, 3-4 words, never across lines) timed from audio/vo_words.json -> film/caps.js.
Film time = VO time + OFF."""
import json, re, pathlib
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
OFF = 0.15
words = json.load(open(W / "audio" / "vo_words.json"))
txt = open(W / "src" / "vo_gen.py", encoding="utf-8").read()
LINES = eval(re.search(r"LINES = (\[.*?\n\])", txt, re.S).group(1), {"NOOR": "NOOR", "RAJU": "RAJU", "BUNTY": "BUNTY"})
NUM = {"2000": "two thousand", "41": "forty one", "6": "six", "1": "one"}
def toks(s):
    s = s.lower().replace("-", " ").replace("…", " ").replace("link u t m", "linkutm")
    s = re.sub(r"\d+", lambda m: NUM.get(m.group(0), m.group(0)), s)
    return re.sub(r"[^a-z0-9 ]", " ", s).split()
caps = []
for li, (spk, line) in enumerate(LINES):
    disp = re.sub(r"\[[^\]]*\]\s*", "", line).replace("link-U-T-M", "linkutm").replace('"', "")
    sw = disp.split()
    lt = [w for w in words if w["line"] == li]
    k, timed = 0, []
    for w in sw:
        n = len(toks(w))
        seg = lt[k:k + n] if n else []
        t0 = seg[0]["t0"] if seg else (timed[-1][2] if timed else lt[0]["t0"])
        t1 = seg[-1]["t1"] if seg else t0
        timed.append([w, t0 + OFF, t1 + OFF]); k += n
    for i in range(1, len(timed) - 1):            # unmatched word stuck to the previous one, long gap after: snap forward
        if timed[i][1] - timed[i - 1][1] < 0.08 and timed[i + 1][1] - timed[i][1] > 0.9:
            timed[i][1] = timed[i + 1][1] - 0.32; timed[i][2] = timed[i + 1][1] - 0.04
    # sentences first, then balanced <=4-word chunks inside each sentence; merge 1-word sentences with a neighbour
    sents, cur = [], []
    for x in timed:
        cur.append(x)
        if re.search(r"[.?!…:]$", x[0]): sents.append(cur); cur = []
    if cur: sents.append(cur)
    SPLIT = {1: [1], 2: [2], 3: [3], 4: [4], 5: [3, 2], 6: [3, 3], 7: [4, 3], 8: [4, 4], 9: [3, 3, 3], 10: [4, 3, 3], 11: [4, 4, 3], 12: [4, 4, 4]}
    chunks = []
    for s in sents:
        if len(s) == 1 and chunks and len(chunks[-1]) < 4 and s[0][1] - chunks[-1][-1][2] < 0.6: chunks[-1] += s; continue
        i = 0
        for n in SPLIT.get(len(s), [4] * (len(s) // 4) + ([len(s) % 4] if len(s) % 4 else [])):
            chunks.append(s[i:i + n]); i += n
    for c in chunks:
        caps.append({"spk": spk, "line": li, "a": round(c[0][1] - 0.05, 3), "b": round(c[-1][2] + 0.12, 3),
                     "w": [[x[0], round(x[1], 3)] for x in c]})
for i in range(len(caps) - 1):
    if caps[i + 1]["a"] - caps[i]["b"] < 0.25: caps[i]["b"] = caps[i + 1]["a"]
(W / "film" / "caps.js").write_text("window.CAPS=" + json.dumps(caps, ensure_ascii=False) + ";", encoding="utf-8")
for c in caps: print(f"{c['a']:6.2f}-{c['b']:6.2f} {c['spk']:5s} {' '.join(x[0] for x in c['w'])}")
