"""Bundle the serialized pages into film/ui/ui_bundle.js (window.UI = {css, pages, meta}).
The film's document is 2160 px wide, so the page CSS is resolved for a real 430x932 phone first:
- width media queries are evaluated against 430 px (true -> unwrapped, false -> dropped)
- vh/svh/dvh/lvh -> px of 932, vw -> px of 430
- live animations/transitions off (the film timeline drives every motion)."""
import json, re, pathlib
UI = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\film\ui")
VW, VH = 430, 932

def px(v, unit):
    v = float(v); return v * 16 if unit in ("rem", "em") else v

def cond_true(cond, VW=VW, VH=VH):
    """evaluate a media condition for a 430x932 touch phone; None = unknown (keep wrapped)"""
    c = cond.strip().lower()
    if re.search(r"\b(print)\b", c): return False
    res = []
    for m in re.finditer(r"\(\s*(min-width|max-width|min-height|max-height)\s*:\s*([\d.]+)(px|rem|em)\s*\)", c):
        k, v = m.group(1), px(m.group(2), m.group(3)); dim = VW if "width" in k else VH
        res.append(dim >= v if k.startswith("min") else dim <= v)
    for m in re.finditer(r"\(\s*(width|height)\s*(>=|<=|>|<)\s*([\d.]+)(px|rem|em)\s*\)", c):
        dim = VW if m.group(1) == "width" else VH; v = px(m.group(3), m.group(4)); op = m.group(2)
        res.append({">=": dim >= v, "<=": dim <= v, ">": dim > v, "<": dim < v}[op])
    if "hover: hover" in c or "hover:hover" in c or "pointer: fine" in c: res.append(False)
    if "prefers-reduced-motion: reduce" in c: res.append(False)
    if "prefers-color-scheme: dark" in c: res.append(False)
    if not res: return None
    if " or " in c or "," in c: return any(res)
    return all(res)

def resolve_media(css, vw=VW, vh=VH):
    out, i = [], 0
    while True:
        j = css.find("@media", i)
        if j < 0: out.append(css[i:]); break
        out.append(css[i:j])
        b = css.find("{", j); cond = css[j + 6:b]
        depth, k = 1, b + 1
        while depth:
            if css[k] == "{": depth += 1
            elif css[k] == "}": depth -= 1
            k += 1
        inner = resolve_media(css[b + 1:k - 1], vw, vh); t = cond_true(cond, vw, vh)
        if t is True: out.append(inner)
        elif t is None: out.append("@media" + cond + "{" + inner + "}")
        i = k
    return "".join(out)

def units(css, VW=VW, VH=VH):
    css = re.sub(r"(?<![\w-])(-?\d*\.?\d+)(?:d|s|l)?vh\b", lambda m: f"{float(m.group(1)) * VH / 100:.2f}px", css)
    css = re.sub(r"(?<![\w-])(-?\d*\.?\d+)(?:d|s|l)?vw\b", lambda m: f"{float(m.group(1)) * VW / 100:.2f}px", css)
    return css.replace("background-attachment: fixed", "background-attachment: scroll")

meta = json.loads((UI / "pages.json").read_text(encoding="utf-8"))
import subprocess, hashlib
FF = r"E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"
def vid_still(m):
    url = m.group(1); name = "vs_" + hashlib.md5(url.encode()).hexdigest()[:10] + ".jpg"; dst = UI / "assets" / name
    if not dst.exists(): subprocess.run([FF, "-v", "error", "-y", "-ss", "1.0", "-i", url, "-frames:v", "1", "-q:v", "2", str(dst)], check=True)
    return 'src="ui/assets/' + name + '" data-was-video="' + url + '"'
def fix_video(h): return re.sub(r'src="" data-was-video="([^"]+)"', vid_still, h)
pages = {n: fix_video(units((UI / f"{n}.html").read_text(encoding="utf-8"))) for n in meta}
css = units(resolve_media((UI / "page.css").read_text(encoding="utf-8")))
css += "\n*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}\n.__html,.__body{margin:0;min-height:100%;background:transparent!important;}\n"
fc = (UI / "fonts.css").read_text(encoding="utf-8").replace("ui/assets/", "assets/")
(UI / "fonts_film.css").write_text(fc, encoding="utf-8")
FAMS = sorted(set(re.findall(r"font-family:\s*[\x27\"]?([^;\x27\"]+)[\x27\"]?;", fc)))
(UI / "page_film.css").write_text(css, encoding="utf-8")
emeta = json.loads((UI / "editor.json").read_text(encoding="utf-8"))
ed = {n: (UI / f"ed_{n}.html").read_text(encoding="utf-8") for n in emeta}
ecss = units(resolve_media((UI / "editor.css").read_text(encoding="utf-8"), 1440, 900), 1440, 900)
ecss += "\n*,*::before,*::after{animation:none!important;transition:none!important}\n[role=dialog]{max-height:none!important;position:static!important;transform:none!important;}\n"
(UI / "ui_bundle.js").write_text("window.UI=" + json.dumps({"css": css, "pages": pages, "meta": meta, "fams": FAMS, "ecss": ecss, "ed": ed, "emeta": emeta}, ensure_ascii=False) + ";", encoding="utf-8")
print("bundled", list(pages), round((UI / "ui_bundle.js").stat().st_size / 1e6, 2), "MB; media left:", css.count("@media"))
