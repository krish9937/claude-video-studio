"""Voice denoise without downloads: noise profile from the pauses between words (word timings) -> smoothed
over-subtraction Wiener gain (STFT, torch) -> extra smooth gate in pauses. Writes film/audio/voice_dn.wav (48 kHz mono).
usage: denoise.py [strength=1.0]"""
import sys, json, os, subprocess, numpy as np, torch
R = r"E:\video studio and claude work\work\reel-dec22"; FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
A = os.path.join(R, "film", "audio"); K = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
SR = 48000
raw = subprocess.run([FF, "-v", "error", "-i", os.path.join(A, "voice_raw.wav"), "-af", "highpass=f=90:poles=2,highpass=f=70", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = torch.from_numpy(np.frombuffer(raw, np.float32).copy())
TEST = os.environ.get("DN_TEST") == "1"   # process the UNCUT source to measure real pauses
W = json.load(open(os.path.join(R, "build", "words_out.json")))["words"]
if TEST:
    raw = subprocess.run([FF, "-v", "error", "-i", r"C:\Users\krish\OneDrive\Desktop\Photos-1-001 (1)\586AD3AB-41D3-4176-A2FB-AD4E19647EC2.MP4", "-vn", "-af", "highpass=f=90:poles=2,highpass=f=70", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = torch.from_numpy(np.frombuffer(raw, np.float32).copy())
    W = [{"s": s, "e": e} for s, e, _ in json.load(open(os.path.join(R, "raw", "words", "words.json")))]
N_FFT, HOP = 2048, 512
win = torch.hann_window(N_FFT)
X = torch.stft(x, N_FFT, HOP, window=win, return_complex=True)          # [F, T]
P = X.abs() ** 2; T = P.shape[1]; ft = np.arange(T) * HOP / SR
speech = np.zeros(T, bool)
for w in W: speech |= (ft >= w["s"] - 0.10) & (ft <= w["e"] + 0.12)
quiet = ~speech
print("noise frames", quiet.sum(), "of", T)
# noise PSD from the UNCUT source pauses (the cut has almost none): same room + mic
SRC = r"C:\Users\krish\OneDrive\Desktop\Photos-1-001 (1)\586AD3AB-41D3-4176-A2FB-AD4E19647EC2.MP4"
rs = subprocess.run([FF, "-v", "error", "-i", SRC, "-vn", "-af", "highpass=f=90:poles=2,highpass=f=70", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
xs = torch.from_numpy(np.frombuffer(rs, np.float32).copy())
Ps = torch.stft(xs, N_FFT, HOP, window=win, return_complex=True).abs() ** 2
fs = np.arange(Ps.shape[1]) * HOP / SR
sp = np.zeros(Ps.shape[1], bool)
for s, e, _ in json.load(open(os.path.join(R, "raw", "words", "words.json"))): sp |= (fs >= s - 0.12) & (fs <= e + 0.15)
qs = (~sp) & (fs > 1.2)                       # skip the sit-down rustle at the start
print("source pause frames", qs.sum(), "=", round(qs.sum() * HOP / SR, 2), "s")
# noise PSD: mean of the quietest 70% of pause frames per bin (robust against breaths / clicks)
Pq = Ps[:, torch.from_numpy(qs)]
k = max(1, int(Pq.shape[1] * 0.7))
Nn = torch.sort(Pq, dim=1).values[:, :k].mean(dim=1, keepdim=True)
# decision-directed-ish Wiener gain with over-subtraction
alpha, floor = 2.2 * K, 0.05 / K
VTH = float(os.environ.get("DN_VTH", "-44"))
G = torch.clamp(1 - alpha * Nn / (P + 1e-12), min=0) ** 0.5
G = torch.maximum(G, torch.tensor(floor))
# smooth gain: frequency (5 bins) and time (attack fast, release slow) to avoid musical noise
G = torch.nn.functional.avg_pool1d(G.T[None], 5, 1, 2)[0].T
Gs = G.clone()
for t in range(1, T):
    up = G[:, t] > Gs[:, t - 1]
    Gs[:, t] = torch.where(up, 0.5 * Gs[:, t - 1] + 0.5 * G[:, t], 0.85 * Gs[:, t - 1] + 0.15 * G[:, t])
# extra gate in pauses: -34 dB, 40 ms fade in/out. Opens on word timings OR real voice energy (whisper timings can be
# zero-length / early), with an 80 ms hold, so no syllable is ducked.
y1 = torch.istft(X * Gs, N_FFT, HOP, window=win, length=len(x)).numpy()
nf = min(T, len(y1) // HOP); fdb = np.full(T, -120.0)
fdb[:nf] = 10 * np.log10((y1[: nf * HOP].reshape(nf, HOP) ** 2).mean(1) + 1e-12)
print("frame dB pct 5/10/25/50/90:", np.round(np.percentile(fdb[:nf], [5, 10, 25, 50, 90]), 1), "| word-frame median", round(float(np.median(fdb[:nf][speech[:nf]])), 1), "| pause-frame median", round(float(np.median(fdb[:nf][~speech[:nf]])), 1))
voiced = fdb > VTH
hold = int(0.06 * SR / HOP) + 1
voiced = np.convolve(voiced.astype(float), np.ones(2 * hold + 1), mode="same") > 0
openg = speech | voiced
print("gate open", round(openg.mean() * 100, 1), "% of frames")
g = np.where(openg, 1.0, 10 ** (-34 / 20)).astype(np.float32)
fr = int(0.04 * SR / HOP) + 1
g = np.convolve(np.pad(g, fr, mode="edge"), np.ones(2 * fr + 1) / (2 * fr + 1), mode="same")[fr:-fr]
Y = X * Gs * torch.from_numpy(g)[None]
y = torch.istft(Y, N_FFT, HOP, window=win, length=len(x)).numpy()
def floor_db(sig, mask_frames):
    n = min(len(sig) // HOP, len(mask_frames)); s = sig[: n * HOP].reshape(-1, HOP); mask_frames = mask_frames[:n]
    return 10 * np.log10((s[mask_frames] ** 2).mean() + 1e-12)
quiet = quiet & (ft > 1.2)
print("pause level before %.1f dB, after %.1f dB" % (floor_db(x.numpy(), quiet), floor_db(y, quiet)))
print("speech level before %.1f dB, after %.1f dB" % (floor_db(x.numpy(), speech), floor_db(y, speech)))
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", os.path.join(A, "voice_dn_test.wav" if TEST else "voice_dn.wav")], input=y.astype(np.float32).tobytes(), check=True)
