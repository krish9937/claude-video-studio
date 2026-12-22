"""Speaker alpha matte with rembg isnet-general-use on the GPU (RVM weights not on this machine).
Per frame at 576x1024, temporal smoothing, largest component, upscaled to 1440x2560 grey H.264.
usage: matte_isnet.py in.mp4 out_alpha.mp4   (1440x2560 output; edit W,H,pw,ph for other sizes)
Then: alphamerge with the footage -> VP9 yuva420p webm for the speaker layer (see production-lessons 2026-12-22)."""
import sys, os, subprocess, time
import torch  # loads cuDNN/CUDA dlls so onnxruntime's CUDA provider works
import numpy as np, cv2, onnxruntime as ort
inp, out = sys.argv[1], sys.argv[2]
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
M = r"E:\video studio and claude work\tools\models\rembg\models\isnet-general-use\isnet-general-use.onnx"
W, H, pw, ph, S = 1440, 2560, 576, 1024, 1024
sess = ort.InferenceSession(M, providers=["CUDAExecutionProvider", "CPUExecutionProvider"])
iname = sess.get_inputs()[0].name
rd = subprocess.Popen([FF, "-v", "error", "-i", inp, "-vf", f"scale={pw}:{ph}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                       "-c:v", "libx264", "-preset", "fast", "-crf", "8", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
mean, std = np.array([0.5, 0.5, 0.5], np.float32), np.array([1.0, 1.0, 1.0], np.float32)
prev, n, t0 = None, 0, time.time()
while True:
    b = rd.stdout.read(pw * ph * 3)
    if len(b) < pw * ph * 3: break
    im = np.frombuffer(b, np.uint8).reshape(ph, pw, 3)
    x = cv2.resize(im, (S, S), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
    x = ((x - mean) / std).transpose(2, 0, 1)[None]
    o = sess.run(None, {iname: x})[0][0, 0]
    o = (o - o.min()) / max(1e-6, o.max() - o.min())
    al = cv2.resize(o, (pw, ph), interpolation=cv2.INTER_LINEAR)
    if prev is not None: al = 0.65 * al + 0.35 * prev
    prev = al
    a8 = (np.clip(al, 0, 1) * 255).astype(np.uint8)
    _, bw = cv2.threshold(a8, 128, 255, cv2.THRESH_BINARY)
    nl, lab, st, _ = cv2.connectedComponentsWithStats(bw)
    if nl > 1:
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        keep = cv2.dilate((lab == big).astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
        a8 = np.minimum(a8, keep)
    up = cv2.resize(a8, (W, H), interpolation=cv2.INTER_CUBIC)
    wr.stdin.write(up.tobytes()); n += 1
    if n % 300 == 0: print(n, round((time.time() - t0) / n, 3), "s/f", flush=True)
wr.stdin.close(); wr.wait(); print("done", n, round((time.time() - t0) / max(n, 1), 3), "s/f")
