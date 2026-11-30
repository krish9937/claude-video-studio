"""Static assets: real QR (lnkutm.me/you), comic maps, OFL comic fonts (Comic Neue Bold, Bangers) vendored locally."""
import pathlib, re, urllib.request, segno
A = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\film\assets"); (A / "img").mkdir(parents=True, exist_ok=True); (A / "fonts").mkdir(exist_ok=True)
# real QR codes
segno.make("https://lnkutm.me/you", error="h").save(str(A / "img" / "qr_you.png"), scale=40, border=2, dark="#111111", light="#ffffff")
segno.make("https://lnkutm.me/you", error="h").save(str(A / "img" / "qr_you.svg"), scale=10, border=2, dark="#111111", light="#ffffff")

def comic_map(name, label, roads_seed):
    ink, cream, blue, yel, org = "#111111", "#fff6e5", "#3fa9f5", "#ffd23f", "#ff6200"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="500" viewBox="0 0 860 500">',
         '<defs><pattern id="dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.8" fill="#e8c98f"/></pattern></defs>',
         f'<rect width="860" height="500" fill="{cream}"/><rect width="860" height="500" fill="url(#dots)"/>',
         f'<path d="M-20 360 C 160 320 300 420 520 360 S 800 300 900 330 L900 520 L-20 520Z" fill="{blue}" stroke="{ink}" stroke-width="5"/>',
         f'<rect x="70" y="60" width="170" height="110" rx="10" fill="#bfe6a8" stroke="{ink}" stroke-width="5"/>',
         f'<rect x="600" y="70" width="190" height="120" rx="10" fill="#ffd8a8" stroke="{ink}" stroke-width="5"/>']
    for d in roads_seed:
        s.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="26" stroke-linecap="round"/>')
        s.append(f'<path d="{d}" fill="none" stroke="{yel}" stroke-width="16" stroke-linecap="round"/>')
    s.append(f'<g transform="translate(430 236)"><ellipse cx="0" cy="66" rx="34" ry="10" fill="rgba(0,0,0,.25)"/>'
             f'<path d="M0 64 C -10 40 -46 10 -46 -22 A 46 46 0 1 1 46 -22 C 46 10 10 40 0 64Z" fill="{org}" stroke="{ink}" stroke-width="6"/>'
             f'<circle cx="0" cy="-22" r="17" fill="#fff" stroke="{ink}" stroke-width="5"/></g>')
    if label: s.append(f'<g transform="translate(430 120)"><rect x="-170" y="-34" width="340" height="56" rx="12" fill="#fff" stroke="{ink}" stroke-width="5"/>'
             f'<text x="0" y="4" text-anchor="middle" font-family="Poppins, Arial" font-weight="700" font-size="26" fill="{ink}">{label}</text></g>')
    s.append("</svg>")
    (A / "img" / name).write_text("".join(s), encoding="utf-8")

comic_map("map_night.svg", None, ["M-20 250 L 880 230", "M 300 -20 C 320 160 280 300 330 520", "M 560 -20 L 600 520"])
comic_map("map_office.svg", None, ["M-20 200 C 300 260 600 180 880 220", "M 420 -20 L 400 520", "M 150 520 L 700 -20"])

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"}
css = urllib.request.urlopen(urllib.request.Request("https://fonts.googleapis.com/css2?family=Bangers&family=Comic+Neue:wght@700&display=swap", headers=UA), timeout=60).read().decode()
out = []
for blk in re.findall(r"/\*\s*([\w-]+)\s*\*/\s*(@font-face\s*\{[^}]*\})", css):
    sub, ff = blk
    if sub != "latin": continue
    url = re.search(r"url\(([^)]+)\)", ff).group(1)
    fam = re.search(r"font-family:\s*'([^']+)'", ff).group(1).replace(" ", "")
    fn = f"{fam}.woff2"; (A / "fonts" / fn).write_bytes(urllib.request.urlopen(url, timeout=60).read())
    out.append(ff.replace(url, f"fonts/{fn}"))
(A / "comic_fonts.css").write_text("\n".join(out), encoding="utf-8")
print("assets ok", [p.name for p in (A / "fonts").iterdir()])
