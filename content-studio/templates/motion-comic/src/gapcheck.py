import json, subprocess, numpy as np
A = r"E:\video studio and claude work\work\momo-comic\audio"; FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"; SR = 16000
v = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", A + r"\vo.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
w = json.load(open(A + r"\vo_words.json"))
for li in sorted({x["line"] for x in w if x["spk"] == "NOOR"}):
    lt = [x for x in w if x["line"] == li]
    s = v[int(lt[0]["t0"] * SR):int(lt[-1]["t1"] * SR)]
    h = 160; e = np.sqrt((s[:len(s) // h * h].reshape(-1, h) ** 2).mean(1)) < 10 ** (-45 / 20)
    run = best = 0
    for q in e: run = run + 1 if q else 0; best = max(best, run)
    print(f"L{li+1:02d} longest pause inside the sentence: {best * h / SR:.2f}s")
