"""ElevenLabs Music (2 takes) + SFX for the momo comic. Key read from the workspace .env, never printed."""
import pathlib, requests, subprocess, concurrent.futures as cf
KEY = [l.split("=", 1)[1].strip().strip('"') for l in open(r"E:\video studio and claude work\.env") if l.startswith("ELEVENLABS_API_KEY")][0]
A = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\audio"); S = A / "sfx"; S.mkdir(parents=True, exist_ok=True)
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
MUSIC = ("Playful comic-caper instrumental for an animated comic-book story, 112 BPM, 4/4, starts immediately with no fade-in. "
         "Bouncy pizzicato strings, funky slap bass, light brass stabs, tabla and shaker groove, cartoon hits and little stingers. "
         "Fun, cheeky, warm and upbeat, a bit Bollywood-caper. Changes texture every 8 bars, a small lift around 48 s, "
         "brighter and fuller from 50 s, keeps full energy, no breakdowns, no silence, no vocals. Ends on a big final brass hit at about 76 s.")
SFX = [("buzz", "Smartphone vibrating hard on a steel counter, three quick buzzes, close and dry", 1.2),
       ("slap", "A sticker slapped onto a glass window with an open palm, crisp slap, comic", 0.6),
       ("whoosh1", "Fast cartoon whoosh, swish of a comic panel sliding past, short", 0.6),
       ("whoosh2", "Quick airy whoosh with a light rattle, cartoon panel swipe, short", 0.6),
       ("whoosh3", "Bright rising cartoon whoosh, short", 0.6),
       ("pop", "Soft wooden thock pop, like a cork, warm and short, not a ping, not a bell", 0.5),
       ("wind", "Lonely desert wind gust with a tumbleweed rolling on concrete, comedic, short", 2.0),
       ("boing", "Classic cartoon boing spring sound, single, comedic", 0.8),
       ("crowd", "Happy crowd murmur and light cheering at a night street food market, warm", 3.0),
       ("engine", "Small delivery truck engine pulling away down a street, fading out", 3.0),
       ("coo", "A single pigeon cooing twice, close", 1.2),
       ("pow", "Punchy comic-book impact hit, punchy thump with a short sparkle tail, no voice", 0.8),
       ("tear", "Paper tearing quickly, one fast rip, close and crisp", 0.6),
       ("ticks", "Fast soft mechanical counter ticking speeding up, 1.5 seconds", 1.6)]

def music(i):
    r = requests.post("https://api.elevenlabs.io/v1/music", headers={"xi-api-key": KEY, "Content-Type": "application/json"},
                      params={"output_format": "mp3_44100_192"},
                      json={"prompt": MUSIC, "music_length_ms": 78000, "model_id": "music_v2_5", "force_instrumental": True}, timeout=900)
    if r.status_code != 200: return f"music{i}: HTTP {r.status_code} {r.text[:200]}"
    (A / f"music_take{i}.mp3").write_bytes(r.content); return f"music{i}: ok {len(r.content)//1024} KB"

def sfx(j):
    n, p, d = j
    for _ in range(3):
        r = requests.post("https://api.elevenlabs.io/v1/sound-generation", headers={"xi-api-key": KEY},
                          json={"text": p, "duration_seconds": d, "prompt_influence": 0.6}, timeout=180)
        if r.ok:
            (S / f"{n}_raw.mp3").write_bytes(r.content)
            st = subprocess.run([FF, "-i", str(S / f"{n}_raw.mp3"), "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
            mx = float([l for l in st.splitlines() if "max_volume" in l][0].split(":")[1].split()[0])
            subprocess.run([FF, "-v", "error", "-y", "-i", str(S / f"{n}_raw.mp3"), "-af", f"volume={-1-mx}dB", "-ar", "48000",
                            "-c:a", "pcm_s24le", str(S / f"{n}.wav")], check=True)
            return f"sfx {n}: ok"
    return f"sfx {n}: HTTP {r.status_code} {r.text[:120]}"

import sys
if len(sys.argv) > 1:                       # regenerate named SFX only
    for j in SFX:
        if j[0] in sys.argv[1:]: print(sfx(j))
    sys.exit()
with cf.ThreadPoolExecutor(6) as ex:
    futs = [ex.submit(music, i) for i in (1, 2)] + [ex.submit(sfx, j) for j in SFX]
    for f in futs: print(f.result(), flush=True)
