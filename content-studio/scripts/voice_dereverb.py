"""Room-echo removal for the user's selfie voice (user 2026-12-22: "very echoey").
Stage 1: single-channel WPE (linear prediction of late reverb, 16 taps). Gave only ~0.4 dB on this room.
Stage 2: spectral late-reverb suppression (Lebart/Habets): late PSD = exp(-2*delta*Td) * P(t - Td), delta = 3 ln10 / RT60,
         gain = max(1 - BETA * late/P, GMIN), smoothed. This is the part that removes the audible room tail.
Pure numpy, no model download.  usage: dereverb.py [in.wav] [out.wav]   env DR_RT60 (0.6), DR_BETA (1.0), DR_GMIN_DB (-14)
Prints the tail energy 60-200 ms after energy-detected word offsets (relative to the word) before -> after."""
import os, sys, subprocess, numpy as np
R = r"E:\video studio and claude work\work\reel-dec22b"
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
A = os.path.join(R, "film", "audio"); SR = 48000
NFFT, HOP = 2048, 512
RT60 = float(os.environ.get("DR_RT60", 0.6)); BETA = float(os.environ.get("DR_BETA", 1.0)); GMIN = 10 ** (float(os.environ.get("DR_GMIN_DB", -14)) / 20)
TAPS, DELAY, ITERS = 16, 3, 3
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(A, "voice_dn.wav")
dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(A, "voice_dr.wav")
x = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, np.float32).astype(np.float64)
win = np.hanning(NFFT + 1)[:-1]
pad = np.concatenate([np.zeros(NFFT), x, np.zeros(NFFT)])
nfr = 1 + (len(pad) - NFFT) // HOP
fr = np.lib.stride_tricks.as_strided(pad, (nfr, NFFT), (pad.strides[0] * HOP, pad.strides[0]))
Y = np.fft.rfft(fr * win, axis=1).T.astype(np.complex64)          # (F, T)
F, T = Y.shape

# ---- stage 1: WPE ----
D = Y.copy()
for f0 in range(0, F, 96):
    y = Y[f0:f0 + 96]
    X = np.zeros(y.shape + (TAPS,), np.complex64)
    for k in range(TAPS):
        s = DELAY + k; X[:, s:, k] = y[:, :T - s]
    d = y
    for _ in range(ITERS):
        p = np.abs(d) ** 2
        p = (np.pad(p, ((0, 0), (1, 1)), mode="edge")[:, :-2] + p + np.pad(p, ((0, 0), (1, 1)), mode="edge")[:, 2:]) / 3
        lam = np.maximum(p, 1e-10 + 1e-6 * p.max())
        Xw = X / lam[..., None]
        Rm = np.einsum("ftk,ftl->fkl", Xw.conj(), X) + 1e-6 * np.eye(TAPS, dtype=np.complex64)
        g = np.linalg.solve(Rm, np.einsum("ftk,ft->fk", Xw.conj(), y)[..., None])[..., 0]
        d = y - np.einsum("ftk,fk->ft", X, g)
    D[f0:f0 + 96] = d

# ---- stage 2: late-reverb spectral suppression ----
P = np.abs(D) ** 2
Ps = P.copy()
for t in range(1, T): Ps[:, t] = 0.5 * Ps[:, t - 1] + 0.5 * P[:, t]   # short recursive smoothing
Nd = max(1, int(round(0.05 * SR / HOP))); Td = Nd * HOP / SR
delta = 3 * np.log(10) / RT60
late = np.zeros_like(Ps); late[:, Nd:] = np.exp(-2 * delta * Td) * Ps[:, :-Nd]
G = np.maximum(1 - BETA * late / np.maximum(Ps, 1e-14), GMIN)
for t in range(1, T): G[:, t] = np.where(G[:, t] > G[:, t - 1], G[:, t], 0.6 * G[:, t - 1] + 0.4 * G[:, t])   # fast open, smooth close
G = (np.pad(G, ((1, 1), (0, 0)), mode="edge")[:-2] + G + np.pad(G, ((1, 1), (0, 0)), mode="edge")[2:]) / 3          # across frequency
D = D * G.astype(np.float32)

out = np.fft.irfft(D.T, n=NFFT, axis=1) * win
yv = np.zeros(len(pad)); ws = np.zeros(len(pad))
for i in range(nfr):
    yv[i * HOP:i * HOP + NFFT] += out[i]; ws[i * HOP:i * HOP + NFFT] += win ** 2
yv = (yv / np.maximum(ws, 1e-8))[NFFT:NFFT + len(x)]
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", dst], input=yv.astype(np.float32).tobytes(), check=True)

def tail(sig):                         # offsets found on the INPUT envelope so both use the same instants
    h = int(0.005 * SR); n = len(x) // h
    env = 10 * np.log10(np.mean(x[:n * h].reshape(n, h) ** 2, axis=1) + 1e-12)
    es = 10 * np.log10(np.mean(sig[:n * h].reshape(n, h) ** 2, axis=1) + 1e-12)
    loud = np.percentile(env, 90); r = []
    i = 20
    while i < n - 60:
        if env[i - 20:i].mean() > loud - 8 and env[i - 1] > loud - 10 and env[i + 10:i + 50].max() < loud - 14:   # speech then >=250 ms of no new speech
            r.append(es[i + 12:i + 40].mean() - es[i - 20:i].mean()); i += 60
        else: i += 1
    return (np.median(r) if r else float("nan")), len(r)
lv = lambda s: 10 * np.log10(np.mean(s ** 2) + 1e-12)
a, b = tail(x), tail(yv)
print("RT60 %.2f beta %.1f gmin %.0f dB | tail rel word %.1f -> %.1f dB (n=%d) | level %.1f -> %.1f" % (RT60, BETA, 20 * np.log10(GMIN), a[0], b[0], a[1], lv(x), lv(yv)))
