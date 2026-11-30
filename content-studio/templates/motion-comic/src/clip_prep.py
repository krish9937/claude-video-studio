"""Per clip: trim the clean range -> ESRGAN anime x2 (GPU) -> real QR composited on the tracked white sticker
(only on near-white pixels, so hands stay in front) [-> phone-screen viewfinder] -> 3840x2160 24 fps mp4.
Usage: clip_prep.py <clip> <t0> <t1> [roi x0 y0 x1 y1 (source px)] [phone]"""
import sys, subprocess, pathlib, shutil, json
import numpy as np, cv2
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
FFM = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
RE = r"E:\video studio and claude work\tools\realesrgan\realesrgan-ncnn-vulkan.exe"
MODELS = r"E:\video studio and claude work\tools\realesrgan\models"
cid, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
roi = list(map(int, sys.argv[5:9])) if len(sys.argv) > 8 and sys.argv[4] == "roi" else None
phone = "phone" in sys.argv
until = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("until=")), 99.0)
tmp = W / "art" / "work" / cid; shutil.rmtree(tmp, ignore_errors=True); (tmp / "a").mkdir(parents=True); (tmp / "b").mkdir()
subprocess.run([FFM, "-v", "error", "-ss", f"{t0:.4f}", "-i", str(W / "art" / "raw" / f"{cid}.mp4"), "-t", f"{t1 - t0:.4f}",
                "-vsync", "0", str(tmp / "a" / "f%04d.png")], check=True)
subprocess.run([RE, "-i", str(tmp / "a"), "-o", str(tmp / "b"), "-n", "realesr-animevideov3", "-s", "2", "-m", MODELS, "-f", "png"],
               check=True, capture_output=True)
QR = cv2.imread(str(W / "film" / "assets" / "img" / "qr_you.png"))
frames = sorted((tmp / "b").glob("f*.png"))
S = 2.0                                                    # upscale factor
track, prev = [], None

def find_sticker(img, roi_s, prev):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 228) & (hsv[..., 1] < 40)).astype(np.uint8) * 255
    if roi_s:
        z = np.zeros_like(m); x0, y0, x1, y1 = roi_s; z[y0:y1, x0:x1] = m[y0:y1, x0:x1]; m = z
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    best, score = None, -1
    for c in cs:
        a = cv2.contourArea(c)
        if a < 2500: continue
        hull = cv2.convexHull(c)
        q = cv2.approxPolyDP(hull, 0.04 * cv2.arcLength(hull, True), True)
        if len(q) != 4: q = cv2.boxPoints(cv2.minAreaRect(c)).reshape(-1, 1, 2)
        q = q.reshape(4, 2).astype(np.float32)
        ctr = q.mean(0)
        s = a - (np.linalg.norm(ctr - prev.mean(0)) * 40 if prev is not None else 0)
        if s > score: best, score = q, s
    if best is None: return None
    # order TL, TR, BR, BL
    c = best.mean(0); ang = np.arctan2(best[:, 1] - c[1], best[:, 0] - c[0]); best = best[np.argsort(ang)]
    tl = np.argmin(best.sum(1)); best = np.roll(best, -tl, axis=0)
    return best

miss = 0
for fp in frames:
    img = cv2.imread(str(fp))
    q = find_sticker(img, [int(v * S) for v in roi] if roi else None, prev) if (roi and len(track) / 24 < until) else None
    if q is not None and prev is not None and np.abs(q - prev).max() > 60 * S: q = None   # jump = bad detection
    if q is None and prev is not None and miss < 4: q = prev; miss += 1               # brief hold only
    elif q is not None: miss = 0
    track.append(q.tolist() if q is not None else None); prev = q
# temporal smoothing of corners
arr = [np.array(t) if t is not None else None for t in track]
sm = []
for i in range(len(arr)):
    win = [arr[j] for j in range(max(0, i - 2), min(len(arr), i + 3)) if arr[j] is not None]
    sm.append(np.mean(win, 0) if win else None)

phone_track = []
PHONE_ROI = [180, 120, 1500, 1076]          # where the customer's phone screen can be (source px)
VF = None
if phone:                                    # camera viewfinder: the truck window with the real QR, scan brackets
    VW_, VH_ = 600, 1240
    VF = np.full((VH_, VW_, 3), (60, 50, 40), np.uint8)
    base = cv2.imread(str(W / "art" / "raw" / "C7s.jpg"))
    h0, w0 = base.shape[:2]
    crop = base[int(h0 * 0.22):int(h0 * 0.62), int(w0 * 0.43):int(w0 * 0.62)]
    crop = cv2.resize(crop, (VW_, int(VW_ * crop.shape[0] / crop.shape[1])))
    y0 = (VH_ - crop.shape[0]) // 2; VF[y0:y0 + crop.shape[0]] = crop
    VF = cv2.GaussianBlur(VF, (0, 0), 1.2)
    qs = 300; qx, qy = (VW_ - qs) // 2, (VH_ - qs) // 2
    VF[qy - 16:qy + qs + 16, qx - 16:qx + qs + 16] = 255
    VF[qy:qy + qs, qx:qx + qs] = cv2.resize(QR, (qs, qs), interpolation=cv2.INTER_AREA)
    for (cx, cy, dx, dy) in [(qx - 40, qy - 40, 1, 1), (qx + qs + 40, qy - 40, -1, 1), (qx - 40, qy + qs + 40, 1, -1), (qx + qs + 40, qy + qs + 40, -1, -1)]:
        cv2.line(VF, (cx, cy), (cx + 70 * dx, cy), (63, 210, 255), 12); cv2.line(VF, (cx, cy), (cx, cy + 70 * dy), (63, 210, 255), 12)
    cv2.rectangle(VF, (90, qy + qs + 100), (VW_ - 90, qy + qs + 180), (255, 255, 255), -1)
    cv2.putText(VF, "lnkutm.me/you", (125, qy + qs + 155), cv2.FONT_HERSHEY_DUPLEX, 1.25, (17, 17, 17), 2, cv2.LINE_AA)
for i, fp in enumerate(frames):
    img = cv2.imread(str(fp)); q = sm[i]
    if q is not None:
        c = q.mean(0); qi = c + (q - c) * 0.86                       # inset: sticker keeps a white border
        H = cv2.getPerspectiveTransform(np.float32([[0, 0], [QR.shape[1], 0], [QR.shape[1], QR.shape[0]], [0, QR.shape[0]]]), qi.astype(np.float32))
        wq = cv2.warpPerspective(QR, H, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA, borderValue=(255, 255, 255))
        cover = cv2.warpPerspective(np.full(QR.shape[:2], 255, np.uint8), H, (img.shape[1], img.shape[0]))
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        white = ((hsv[..., 2] > 200) & (hsv[..., 1] < 60)).astype(np.float32)
        white = cv2.GaussianBlur(white, (5, 5), 0)
        a = (cover.astype(np.float32) / 255) * white
        ink = np.minimum(wq.astype(np.float32) * 1.0 + 26, 255)       # QR ink = #1a1a1a, multiplied into the sticker
        out = img.astype(np.float32) * (1 - a[..., None]) + (img.astype(np.float32) * ink / 255) * a[..., None]
        img = out.astype(np.uint8)
    if phone:
        pq = find_sticker(img, [int(v * S) for v in PHONE_ROI], None)
        if pq is not None and cv2.contourArea(pq.astype(np.float32)) > 40000 and (np.linalg.norm(pq[3] - pq[0]) / max(1, np.linalg.norm(pq[1] - pq[0]))) > 1.5:
            c = pq.mean(0); pq = c + (pq - c) * 0.97
            Hp = cv2.getPerspectiveTransform(np.float32([[0, 0], [VF.shape[1], 0], [VF.shape[1], VF.shape[0]], [0, VF.shape[0]]]), pq.astype(np.float32))
            wv = cv2.warpPerspective(VF, Hp, (img.shape[1], img.shape[0]), flags=cv2.INTER_AREA)
            cv_ = cv2.warpPerspective(np.full(VF.shape[:2], 255, np.uint8), Hp, (img.shape[1], img.shape[0]))
            hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
            white = cv2.GaussianBlur(((hsv[..., 2] > 200) & (hsv[..., 1] < 60)).astype(np.float32), (5, 5), 0)
            a = (cv_.astype(np.float32) / 255) * white
            img = (img * (1 - a[..., None]) + wv * a[..., None]).astype(np.uint8)
            phone_track.append(pq.tolist())
        else: phone_track.append(None)
    cv2.imwrite(str(fp), img)
if phone: json.dump(phone_track, open(tmp / "phone_track.json", "w"))
json.dump({"track": [t.tolist() if t is not None else None for t in sm], "scale": S}, open(tmp / "track.json", "w"))
out = W / "film" / "assets" / "clips" / f"{cid}.mp4"; out.parent.mkdir(parents=True, exist_ok=True)
subprocess.run([FFM, "-v", "error", "-y", "-framerate", "24", "-i", str(tmp / "b" / "f%04d.png"),
                "-vf", "scale=3870:2160:flags=lanczos,crop=3840:2160:15:0,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "14",
                "-r", "24", str(out)], check=True)
print(cid, len(frames), "frames ->", out, "| sticker frames:", sum(t is not None for t in sm))
