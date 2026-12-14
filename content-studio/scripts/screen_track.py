"""screen_track.py - stable screen replacement on a green phone/laptop screen in an AI (Kling/Veo/Seedance) or filmed clip.

WHY: the old way (find the green area every frame -> 4 corners -> warp) makes the inserted screen SHAKE against the hand:
fingers over the green edge, rounded corners, compression/blur, upscaling and RIFE in-between frames each move the
"corners" a few px per frame (Rogue QR 2026: up to 6.6 px frame-to-frame at 1440x2560).

HOW (this script):
  1. Track on the clip's REAL frames only (24/30 fps source), never on upscaled or RIFE-interpolated frames.
  2. Rigid tracking: Lucas-Kanade features on the bezel/edge ring around the screen -> one homography per frame step,
     so all 4 corners move together (a thumb over one corner cannot pull it).
  3. Drift correction: the per-frame green-key quad is used only as a slow reference (offset smoothed over ~0.5 s).
  4. Light final smoothing, then Catmull-Rom interpolation to any output time (60 fps, retimed, slowed clips).
  5. Keying/matte still comes from each output frame's own green pixels; only the GEOMETRY comes from the track.

CLI
  python screen_track.py report <clip.mp4>                                   # raw vs old vs tracked shake numbers
  python screen_track.py track  <clip.mp4> <track.json>                      # save the smooth track (clip pixels, per real frame)
  python screen_track.py render <clip.mp4> <screen.mp4> <out.mp4> [--offset S] [--pad 1.035]
                                                                             # composite on the clip's own frames (QA / simple use)
LIBRARY (pipelines like rogue-qr-2026/src/process.py)
  from screen_track import track_clip, quad_at, composite_frame
  T = track_clip(src_frames)                      # list of BGR frames of the ORIGINAL clip
  q = quad_at(T["quads"], clip_time_s * T_fps, sx=OW / clip_w, sy=OH / clip_h)   # output-frame quad
  out = composite_frame(out_frame, screen_bgr, q)
Gate: report "tracked_jitter" p95 should be < ~1 px (source px; jerk also counts real hand acceleration). Check a 100% crop.
"""
import json, os, subprocess, sys
import numpy as np, cv2

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")


# ---------------- green key + raw per-frame quad (reference only) ----------------
def key_mask(fr):
    f = fr.astype(np.int16); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    m = ((g - np.maximum(r, b)) > 40).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))


def order_quad(ap):
    o = np.argsort(np.arctan2(ap[:, 1] - ap[:, 1].mean(), ap[:, 0] - ap[:, 0].mean())); ap = ap[o]
    return np.roll(ap, -int(np.argmin(ap.sum(1))), 0)          # TL, TR, BR, BL


def raw_quad(fr, min_area=None):
    m = key_mask(fr); min_area = min_area or 0.004 * m.size
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cs: return None, None, 0
    c = max(cs, key=cv2.contourArea); a = cv2.contourArea(c)
    if a < min_area: return None, None, a
    hull = cv2.convexHull(c); ap = cv2.approxPolyDP(hull, 0.04 * cv2.arcLength(hull, True), True).reshape(-1, 2).astype(np.float32)
    clean = len(ap) == 4
    if not clean: ap = cv2.boxPoints(cv2.minAreaRect(c)).astype(np.float32)
    return order_quad(ap), clean, a


# ---------------- smoothing helpers ----------------
def gauss_smooth(x, sigma):
    """x: (N, ...) along axis 0, reflect-padded gaussian."""
    if sigma <= 0: return x.copy()
    r = int(3 * sigma + 0.5); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    xp = np.concatenate([x[r:0:-1], x, x[-2:-r - 2:-1]], 0) if len(x) > r + 1 else np.pad(x, [(r, r)] + [(0, 0)] * (x.ndim - 1), mode="edge")
    out = np.zeros_like(x, dtype=np.float64)
    for i, w in enumerate(k): out += w * xp[i:i + len(x)]
    return out


def jitter(q, sigma=3.0):
    """high-frequency shake only: distance of each corner from a gently smoothed path (px). Real hand motion ~0."""
    q = np.asarray(q, np.float64)
    if len(q) < 5: return 0.0, 0.0
    d = np.linalg.norm(q - gauss_smooth(q, sigma), axis=2).max(1)[3:-3]
    return float(d.mean()), float(np.percentile(d, 95))


def jerk(q):
    """per-step shake: max corner 2nd difference (px). Smooth motion ~0, jitter shows up directly."""
    q = np.asarray(q, np.float64)
    if len(q) < 3: return 0.0, 0.0
    d = np.linalg.norm(q[2:] - 2 * q[1:-1] + q[:-2], axis=2).max(1)
    return float(d.mean()), float(np.percentile(d, 95))


# ---------------- rigid track ----------------
def _ring(quad, shape, out_px, in_px):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [quad.astype(np.int32)], 1)
    return (cv2.dilate(m, np.ones((out_px, out_px), np.uint8)) - cv2.erode(m, np.ones((in_px, in_px), np.uint8))).astype(np.uint8) * 255


def _step(g0, g1, quad, pts, model="similarity"):
    """track pts g0->g1 with forward-backward LK, return (new quad, surviving pts in g1) or (None, None)."""
    if pts is None or len(pts) < 12:
        pts = cv2.goodFeaturesToTrack(g0, 400, 0.01, 6, mask=_ring(quad, g0.shape, 41, 9))
        if pts is None or len(pts) < 8: return None, None
    lk = dict(winSize=(21, 21), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 0.01))
    p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, pts, None, **lk)
    p0b, stb, _ = cv2.calcOpticalFlowPyrLK(g1, g0, p1, None, **lk)
    ok = (st[:, 0] == 1) & (stb[:, 0] == 1) & (np.linalg.norm(p0b - pts, axis=2)[:, 0] < 1.0)
    a, b = pts[ok], p1[ok]
    if len(a) < 8: return None, None
    # similarity (move/rotate/scale, 4 DOF) per step: a full homography over-fits noisy points and the error is
    # amplified at the far corners (= shake). Slow perspective change comes back through the drift correction.
    H = None
    if model == "homography": H, inl = cv2.findHomography(a, b, cv2.RANSAC, 2.0)
    if H is None:
        A, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=2.0)
        if A is None: return None, None
        H = np.vstack([A, [0, 0, 1]])
    nq = cv2.perspectiveTransform(quad.reshape(-1, 1, 2).astype(np.float32), H).reshape(4, 2)
    keep = b[inl.ravel() == 1] if inl is not None else b
    return nq, keep.reshape(-1, 1, 2).astype(np.float32)


def track_clip(frames, fps=24.0, drift_sigma_s=0.5, final_sigma_frames=1.5, consist_px=None, model="similarity"):
    """frames: list of BGR frames of the ORIGINAL clip. Returns dict(quads (N,4,2) float, fps, stats)."""
    N = len(frames); H0, W0 = frames[0].shape[:2]; consist_px = consist_px or 0.03 * max(H0, W0)
    raws = [raw_quad(f) for f in frames]
    cand = [i for i, (q, clean, a) in enumerate(raws) if q is not None and clean]
    if not cand: cand = [i for i, (q, _, _) in enumerate(raws) if q is not None]
    if not cand: raise RuntimeError("no green screen found in any frame")
    i0 = max(cand, key=lambda i: raws[i][2])                     # biggest clean view of the screen = anchor
    gray = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
    trk = [None] * N; trk[i0] = raws[i0][0].astype(np.float64); lost = 0
    for rng in (range(i0, N - 1), range(i0, 0, -1)):
        pts = None
        for i in rng:
            j = i + 1 if rng.step == 1 else i - 1
            nq, pts = _step(gray[i], gray[j], trk[i].astype(np.float32), pts, model)
            if nq is None:                                       # tracking failed: fall back to the green quad (or hold)
                lost += 1; pts = None
                nq = raws[j][0] if raws[j][0] is not None else trk[i]
            trk[j] = np.asarray(nq, np.float64)
    trk = np.array(trk)
    # slow drift correction toward the green-key quad, only where it agrees with the track
    d = np.full((N, 4, 2), np.nan)
    for i, (q, clean, _) in enumerate(raws):
        if q is not None and clean and np.abs(q - trk[i]).max() < consist_px: d[i] = q - trk[i]
    good = ~np.isnan(d[:, 0, 0])
    if good.sum() >= 2:
        idx = np.arange(N)
        for c in range(4):
            for k in range(2): d[:, c, k] = np.interp(idx, idx[good], d[good, c, k])
        d = gauss_smooth(d, drift_sigma_s * fps)
    else:
        d = np.zeros_like(trk)
    quads = gauss_smooth(trk + d, final_sigma_frames)
    # stats: raw per-frame, the old 5-frame neighbour mean, and the new track
    rq = np.array([q if q is not None else trk[i] for i, (q, _, _) in enumerate(raws)])
    old = np.array([np.mean([rq[j] for j in range(i - 2, i + 3) if 0 <= j < N and np.abs(rq[j] - rq[i]).max() < 60], 0) for i in range(N)])
    st = {"frames": N, "anchor": i0, "track_lost_steps": lost, "drift_ref_frames": int(good.sum()),
          "raw_jerk_mean_p95": jerk(rq), "old_method_jerk_mean_p95": jerk(old), "tracked_jerk_mean_p95": jerk(quads),
          "raw_jitter_mean_p95": jitter(rq), "old_method_jitter_mean_p95": jitter(old), "tracked_jitter_mean_p95": jitter(quads)}
    return {"quads": quads, "fps": fps, "size": [W0, H0], "stats": st}


def quad_at(quads, t_frame, sx=1.0, sy=1.0):
    """Catmull-Rom interpolation of the track at fractional source frame t_frame, scaled to output pixels."""
    N = len(quads); t = min(max(t_frame, 0.0), N - 1.0); i = int(np.floor(t)); u = t - i
    p = [quads[min(max(k, 0), N - 1)] for k in (i - 1, i, i + 1, i + 2)]
    q = 0.5 * ((2 * p[1]) + (-p[0] + p[2]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (-p[0] + 3 * p[1] - 3 * p[2] + p[3]) * u ** 3)
    return (q * np.array([sx, sy])).astype(np.float32)


def composite_frame(fr, screen, quad, pad=1.035, blur=0.7, gain=0.96):
    """Warp `screen` (BGR) onto `quad` (TL,TR,BR,BL in fr pixels); matte = this frame's green pixels inside the quad."""
    Hh, Ww = fr.shape[:2]; sh, sw = screen.shape[:2]
    ctr = quad.mean(0); q = (ctr + (quad - ctr) * pad).astype(np.float32)
    s = cv2.GaussianBlur(screen, (0, 0), blur) if blur else screen
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]]), q)
    wa = cv2.warpPerspective(s, M, (Ww, Hh), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) * gain
    f = fr.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    reg = np.zeros((Hh, Ww), np.uint8); cv2.fillPoly(reg, [q.astype(np.int32)], 1)
    reg = cv2.dilate(reg, np.ones((9, 9), np.uint8)).astype(np.float32)
    a = cv2.GaussianBlur(np.clip((g - np.maximum(r, b) - 15) / 45, 0, 1) * reg, (0, 0), 1.0)[..., None]
    near = cv2.dilate(reg.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool)
    sp = near & (g > np.maximum(r, b)); f[..., 1][sp] = np.maximum(r, b)[sp]          # green spill off fingers/bezel
    return np.clip(f * (1 - a) + wa * a, 0, 255).astype(np.uint8)


# ---------------- IO + CLI ----------------
def read_video(p):
    cap = cv2.VideoCapture(str(p)); fps = cap.get(cv2.CAP_PROP_FPS) or 24.0; fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    return fr, fps


def _main(a):
    cmd = a[0]
    frames, fps = read_video(a[1])
    T = track_clip(frames, fps)
    print(json.dumps(T["stats"], indent=1))
    if cmd == "track":
        json.dump({"fps": fps, "size": T["size"], "quads": T["quads"].round(3).tolist(), "stats": T["stats"]}, open(a[2], "w"))
    elif cmd == "render":
        scr, sfps = read_video(a[2]); out = a[3]
        off = float(a[a.index("--offset") + 1]) if "--offset" in a else 0.0
        pad = float(a[a.index("--pad") + 1]) if "--pad" in a else 1.035
        H, W = frames[0].shape[:2]
        p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                              "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i, f in enumerate(frames):
            k = min(max(int(round((i / fps + off) * sfps)), 0), len(scr) - 1)
            p.stdin.write(composite_frame(f, scr[k], quad_at(T["quads"], i), pad).tobytes())
        p.stdin.close(); p.wait(); print("wrote", out)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("report", "track", "render"): sys.exit(__doc__)
    _main(sys.argv[1:])
