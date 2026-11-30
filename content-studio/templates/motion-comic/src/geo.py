"""Geometry for the film (clip-css = 1920x1080 basis of each clip; cam px = inside the inked panel). Writes film/geo.js
and extracts the last frame of every prepared clip as its freeze image (assets/frz/<id>.jpg)."""
import json, pathlib, subprocess
import numpy as np
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
FFM = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"; FP = FFM.replace("ffmpeg.exe", "ffprobe.exe")
WORK = W / "art" / "work"
def e2css(p):            # ESRGAN-space (2x of 1928x1076) -> clip css
    return [(p[0] * 3870 / 3856 - 15) / 2, p[1] * 2160 / 2152 / 2]
def raw2css(p):          # raw 1928x1076 -> clip css
    return e2css([p[0] * 2, p[1] * 2])
def cam(p, top=-85):
    return [-7 + p[0] * 0.9708, top + p[1] * 0.9708]
def track_end(cid):
    t = json.load(open(WORK / cid / "track.json"))["track"]
    last = [q for q in t if q is not None][-1]
    return e2css(np.mean(np.array(last), 0).tolist())
geo = {}
geo["qrE"] = track_end("C3")
geo["qrG"] = track_end("C8") if (WORK / "C8" / "track.json").exists() else raw2css([775, 260])
pt = json.load(open(WORK / "C7" / "phone_track.json"))
i = min(38, len(pt) - 1)
while pt[i] is None and i > 0: i -= 1
q = np.array([e2css(v) for v in pt[i]])
x0, y0 = cam(q.min(0).tolist()); x1, y1 = cam(q.max(0).tolist())
geo["phoneF"] = [x0, y0, x1 - x0, y1 - y0]
geo["buntyC"] = raw2css([960, 320])
geo["insetD"] = cam(raw2css([1790, 105]), top=-20)
geo["buntyH"] = raw2css([720, 560]); geo["phoneH"] = raw2css([808, 515]); geo["windowH"] = raw2css([905, 560])
f = raw2css([700, 990]); s = 1.9 * 0.9708
geo["feetH"] = [190 - f[0] * s, 150 - f[1] * s]
geo["pinsA"] = [cam(raw2css(p)) for p in [[95, 200], [205, 185], [310, 205], [1575, 185], [1690, 170], [1805, 205]]]
geo["offB"] = [-515, 165, 740]
(W / "film" / "geo.js").write_text("window.GEO=" + json.dumps(geo) + ";", encoding="utf-8")
print(json.dumps(geo, indent=0))
F = W / "film" / "assets" / "frz"; F.mkdir(exist_ok=True)
for v in sorted((W / "film" / "assets" / "clips").glob("*.mp4")):
    subprocess.run([FFM, "-v", "error", "-y", "-sseof", "-0.1", "-i", str(v), "-frames:v", "1", "-q:v", "2", str(F / f"{v.stem}.jpg")], check=True)
print("freezes:", sorted(p.name for p in F.iterdir()))
