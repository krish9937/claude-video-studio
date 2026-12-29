"""RVM matte on GPU with the PyTorch weights in tools\\rvm (no ONNX needed). Full-res in, grey alpha H.264 out.
usage: rvm_torch.py in.mp4 out_alpha.mp4 W H"""
import sys, subprocess, time, numpy as np, torch
sys.path.insert(0, r"E:\video studio and claude work\tools\rvm")
from model import MattingNetwork
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
inp, out, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
dev = "cuda" if torch.cuda.is_available() else "cpu"
net = MattingNetwork("mobilenetv3").eval().to(dev)
net.load_state_dict(torch.load(r"E:\video studio and claude work\tools\rvm\rvm_mobilenetv3.pth", map_location=dev))
rd = subprocess.Popen([FF, "-v", "error", "-i", inp, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "8", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
rec = [None] * 4; n = 0; t0 = time.time(); prev = None
with torch.no_grad():
    while True:
        b = rd.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        x = torch.from_numpy(np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()).to(dev).permute(2, 0, 1)[None].float() / 255
        fgr, pha, *rec = net(x, *rec, downsample_ratio=0.25)
        a = pha[0, 0]
        a = torch.where(a < 0.04, torch.zeros_like(a), a)
        if prev is not None: a = 0.75 * a + 0.25 * prev
        prev = a
        wr.stdin.write((a.clamp(0, 1) * 255).byte().cpu().numpy().tobytes()); n += 1
wr.stdin.close(); wr.wait(); print("done", n, dev, round((time.time() - t0) / max(n, 1), 3), "s/f")
