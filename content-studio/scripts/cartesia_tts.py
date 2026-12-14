"""Cartesia TTS helper (key from env CARTESIA_API_KEY or ./.env; never commit the key). Usage: python cartesia_tts.py <voice_id> <out.wav> "<text>" [--model sonic-3] [--speed 1.05] [--emotion excited]"""
import json, sys, urllib.request, pathlib, argparse

import os
here = pathlib.Path.cwd()
key = os.environ.get("CARTESIA_API_KEY") or dict(l.strip().split("=", 1) for l in (here / ".env").read_text().splitlines() if "=" in l)["CARTESIA_API_KEY"]

ap = argparse.ArgumentParser()
ap.add_argument("voice"); ap.add_argument("out"); ap.add_argument("text")
ap.add_argument("--model", default="sonic-3"); ap.add_argument("--speed", type=float, default=None)
ap.add_argument("--emotion", default=None); ap.add_argument("--lang", default="en"); ap.add_argument("--volume", type=float, default=None)
a = ap.parse_args()
if a.text.startswith("@"): a.text = pathlib.Path(a.text[1:]).read_text(encoding="utf-8").strip()

body = {"model_id": a.model, "transcript": a.text, "voice": {"mode": "id", "id": a.voice},
        "output_format": {"container": "wav", "encoding": "pcm_s16le", "sample_rate": 48000}, "language": a.lang}
gc = {}
if a.speed: gc["speed"] = a.speed
if a.emotion: gc["emotion"] = a.emotion
if a.volume: gc["volume"] = a.volume
if gc: body["generation_config"] = gc
req = urllib.request.Request("https://api.cartesia.ai/tts/bytes", data=json.dumps(body).encode(),
    headers={"X-API-Key": key, "Cartesia-Version": "2025-04-16", "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        pathlib.Path(a.out).write_bytes(r.read())
    print("ok", a.out)
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:500]); sys.exit(1)
