"""Final mix: VO (+0.15 s) + music bed (track starts 3.6 s in so its last hit lands on the button press) + SFX on visual hits.
Master -12 LUFS, true peak <= -1.2 dBTP. Writes audio/mix.wav."""
import pathlib, subprocess, numpy as np
A = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\audio"); S = A / "sfx"
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
SR, DUR, OFF, MUS_SKIP = 48000, 72.6, 0.15, 3.45
def load(p, extra=()):
    r = subprocess.run([FF, "-v", "error", "-i", str(p), *extra, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()
N = int(DUR * SR)
def place(buf, x, t, g=1.0):
    i = int(t * SR); n = min(len(x), N - i)
    if n > 0 and i >= 0: buf[i:i + n] += x[:n] * g
# voice chain
vo = load(A / "vo.wav", ["-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=6:release=180:makeup=2,equalizer=f=3200:t=q:w=1.2:g=2"])
V = np.zeros((N, 2), np.float32); place(V, vo, OFF)
# sfx cues: (name, time, gain)
import json as _j
VOT = _j.loads(pathlib.Path(r"E:\video studio and claude work\work\momo-comic\film\vot.js").read_text(encoding="utf-8")[len("window.VOT="):-1])
CUES = [("whoosh1", 7.28, .55), ("whoosh2", 10.20, .45), ("whoosh3", 11.13, .45), ("whoosh1", 12.06, .45), ("whoosh2", 13.03, .55),
        ("wind", 13.3, .35), ("boing", 16.32, .55), ("wind", 16.6, .3), ("tear", 20.73, .55), ("buzz", 21.03, .5), ("buzz", 23.33, .5),
        ("pop", 25.40, .5), ("pop", 26.37, .5), ("pop", 27.47, .5), ("pop", 27.85, .5), ("whoosh3", 29.83, .5),
        ("slap", 30.12, .6), ("slap", 33.80, .75), ("pop", 34.14, .5), ("whoosh1", 34.73, .5), ("whoosh2", 36.33, .55),
        ("pop", VOT["map"], .55), ("pop", VOT["menu"], .55), ("pop", VOT["whatsapp"], .55), ("pop", VOT["six"], .6), ("whoosh3", 44.40, .5),
        ("pop", VOT["edits"], .45), ("slap", VOT["qr11"], .55), ("whoosh1", 50.28, .4), ("crowd", 50.3, .32), ("pow", 51.85, .45),
        ("whoosh2", 54.38, .6), ("ticks", 55.0, .4), ("pow", VOT["wins"], .75), ("crowd", 55.0, .22), ("tear", 59.48, .55),
        ("ticks", 59.70, .35), ("whoosh3", VOT["any"] - 0.05, .45), ("pop", VOT["any"] + 0.25, .4), ("pop", VOT["any"] + 0.33, .4), ("pop", VOT["any"] + 0.41, .4), ("pop", VOT["any"] + 0.49, .4),
        ("whoosh1", VOT["ownqr"] - 0.45, .5), ("pop", VOT["ownqr"], .55), ("pop", VOT["domain"] + 0.25, .5), ("whoosh2", 65.13, .55), ("engine", 65.2, .35), ("coo", 65.8, .45),
        ("pow", VOT["lib"] + 0.08, .35), ("pop", VOT["name"] - 0.06, .6)]
X = np.zeros((N, 2), np.float32)
cache = {}
for n, t, g in CUES:
    if n not in cache: cache[n] = load(S / f"{n}.wav")
    place(X, cache[n], t, g)
# music
m = load(A / "music_take1.mp3", ["-ss", str(MUS_SKIP)])
M = np.zeros((N, 2), np.float32); place(M, m, 0.0)
fade = int(0.25 * SR); M[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)[:, None]
for name, arr in (("v", V), ("x", X), ("m", M)): arr.astype(np.float32).tofile(A / f"_{name}.f32")
raw = ["-f", "f32le", "-ar", str(SR), "-ac", "2"]
fc = ("[0:a]loudnorm=I=-14:TP=-2:LRA=7,asplit=2[v][vs];"
      "[2:a]loudnorm=I=-30:TP=-8,volume=-0.5dB[m];"
      "[m][vs]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=320:makeup=1[md];"
      "[1:a]volume=-3dB[x];"
      "[v][md][x]amix=inputs=3:normalize=0,aresample=48000[pre]")
subprocess.run([FF, "-v", "error", "-y", *raw, "-i", str(A / "_v.f32"), *raw, "-i", str(A / "_x.f32"), *raw, "-i", str(A / "_m.f32"),
                "-filter_complex", fc, "-map", "[pre]", "-c:a", "pcm_f32le", str(A / "_pre.wav")], check=True)
# two-pass loudnorm to -12 LUFS, then a true-peak-safe limiter
import json, re
st = subprocess.run([FF, "-i", str(A / "_pre.wav"), "-af", "loudnorm=I=-12:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
j = json.loads(re.search(r"\{[\s\S]*\}", st).group(0))
af = (f"loudnorm=I=-12:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000,alimiter=limit=0.78:level=0,atrim=0:{DUR}")
subprocess.run([FF, "-v", "error", "-y", "-i", str(A / "_pre.wav"), "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", str(A / "mix.wav")], check=True)
out = subprocess.run([FF, "-i", str(A / "mix.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print("\n".join(l for l in out.splitlines()[-12:] if ("I:" in l or "Peak:" in l or "LRA:" in l)))
