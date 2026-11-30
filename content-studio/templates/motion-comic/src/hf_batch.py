# Submit Higgsfield jobs in parallel and download results. Usage: python hf_batch.py jobs.json
import json, subprocess, sys, pathlib, concurrent.futures as cf, re, urllib.request
HF = r"E:\video studio and claude work\tools\node\higgsfield.cmd"
RAW = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\art\raw"); RAW.mkdir(parents=True, exist_ok=True)
jobs = json.load(open(sys.argv[1], encoding="utf-8"))

def run(j):
    args = [HF, "generate", "create", j["model"], "--json", "--wait", "--wait-timeout", "40m", "--wait-interval", "8s"]
    for k, v in j["params"].items():
        for x in (v if isinstance(v, list) else [v]): args += [f"--{k}", str(x)]
    p = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    (RAW / f"{j['id']}.json").write_text(p.stdout + "\n---ERR---\n" + p.stderr, encoding="utf-8")
    urls = re.findall(r'"result_url":\s*"([^"]+)"', p.stdout) or re.findall(r'"url":\s*"(https://[^"]+\.(?:png|jpg|jpeg|webp|mp4))"', p.stdout)
    if not urls: return j["id"], "NO URL: " + (p.stderr[-400:] or p.stdout[-400:])
    u = urls[0]; ext = u.split("?")[0].rsplit(".", 1)[1].lower()
    with urllib.request.urlopen(u, timeout=600) as r: (RAW / f"{j['id']}.{ext}").write_bytes(r.read())
    if ext in ("png", "webp", "jpeg"):
        from PIL import Image
        Image.open(RAW / f"{j['id']}.{ext}").convert("RGB").save(RAW / f"{j['id']}.jpg", quality=95)
    return j["id"], u

with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(run, jobs): print(*r, flush=True)
