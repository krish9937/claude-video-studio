"""Smoothness QA (§10a): pull every frame at each transition (+-10 frames) from a render, flag duplicate frames, blank frames
and jumps, and tile them into sheets. Usage: trans_qa.py <video> <outdir>"""
import sys, subprocess, pathlib
import numpy as np
from PIL import Image, ImageDraw
FFM = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
vid, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
T = [7.30, 10.22, 11.15, 12.08, 13.05, 16.30, 20.75, 25.75, 29.85, 32.10, 34.75, 36.35, 44.30, 47.95, 50.30, 52.70, 54.40, 59.50, 59.70, 62.20, 64.95, 67.42, 69.95]
FPS = 60
rep = []
for k, t in enumerate(T):
    a = max(0, t - 10 / FPS)
    raw = subprocess.run([FFM, "-v", "error", "-ss", f"{a:.4f}", "-i", vid, "-frames:v", "21", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 270, 480, 3).astype(np.int16)
    diffs = [float(np.abs(fr[i] - fr[i - 1]).mean()) for i in range(1, len(fr))]
    blank = [i for i, f in enumerate(fr) if f.std() < 6]
    med = np.median(diffs) if diffs else 0
    jumps = [i for i, d in enumerate(diffs, 1) if d > max(25, med * 6)]
    dups = [i for i, d in enumerate(diffs, 1) if d < 0.05]
    rep.append(f"t={t:6.2f} median_diff={med:5.2f} max={max(diffs):5.1f} blank={blank} jumps={jumps} dups={len(dups)}")
    sheet = Image.new("RGB", (7 * 480, 3 * 270))
    for i, f in enumerate(fr[:21]):
        im = Image.fromarray(f.astype(np.uint8)); ImageDraw.Draw(im).text((4, 4), f"{a + i / FPS:.3f}", fill=(255, 0, 0))
        sheet.paste(im, ((i % 7) * 480, (i // 7) * 270))
    sheet.save(out / f"tr_{k:02d}_{t:.2f}.jpg", quality=80)
print("\n".join(rep))
