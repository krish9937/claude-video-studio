"""Contact sheet per clip: 20 frames (every 0.25 s) with timestamps. Usage: clip_sheet.py C1 C2 ..."""
import sys, subprocess, pathlib
import numpy as np
from PIL import Image, ImageDraw
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\art")
FFM = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"; FP = FFM.replace("ffmpeg.exe", "ffprobe.exe")
for cid in sys.argv[1:]:
    src = W / "raw" / f"{cid}.mp4"
    info = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_frames",
                           "-show_entries", "format=duration", "-of", "csv=p=0"], capture_output=True, text=True, input=None, args=None) if False else None
    meta = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-show_entries",
                           "format=duration", "-of", "default=nw=1", str(src)], capture_output=True, text=True).stdout
    raw = subprocess.run([FFM, "-v", "error", "-i", str(src), "-vf", "fps=4,scale=384:216", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 216, 384, 3)
    n = len(fr); cols = 5; rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 384, rows * 216), "white")
    for i, f in enumerate(fr):
        im = Image.fromarray(f); ImageDraw.Draw(im).text((6, 4), f"{i/4:.2f}s", fill=(255, 0, 0))
        sheet.paste(im, ((i % cols) * 384, (i // cols) * 216))
    sheet.save(W / f"clipsheet_{cid}.jpg", quality=85)
    print(cid, n, "frames@4fps |", meta.replace("\n", " "))
