"""Serialize REAL editor pieces (block rows with tap counts, Add-block picker, QR panel) into film/ui/ed_<name>.html,
editor CSS into film/ui/editor.css (+ fonts appended to fonts.css). Uses the same localize/rescope as serialize.py."""
import json, re, sys, pathlib, urllib.request, urllib.parse
sys.path.insert(0, r"E:\video studio and claude work\work\linkutm-bio-alive\capture")
import capture as C
from playwright.sync_api import sync_playwright
src = open(r"E:\video studio and claude work\work\momo-comic\src\serialize.py", encoding="utf-8").read()
exec(src.split("only = set(sys.argv[1:])")[0])          # fetch, localize, rescope, UI, AS ...
exec("def google_css" + src.split("def google_css")[1].split("with sync_playwright")[0])   # google_css helper

JS_EL = r"""(sel) => {
  let el = null;
  if (sel.startsWith("text:")) { const ts = sel.slice(5).split("|");
    const all = [...document.querySelectorAll("body *")].filter(e => ts.every(t => e.textContent.includes(t)));
    all.sort((a, b) => a.getBoundingClientRect().width * a.getBoundingClientRect().height - b.getBoundingClientRect().width * b.getBoundingClientRect().height); el = all[0];
  } else el = document.querySelector(sel);
  if (!el) return null;
  const r = el.getBoundingClientRect(); const c = el.cloneNode(true);
  c.querySelectorAll("script,[class*=tsqd]").forEach(e => e.remove());
  return { html: c.outerHTML, w: r.width, h: r.height, htmlClass: document.documentElement.className, bodyClass: document.body.className };
}"""
JS_CSS = r"""() => { const o = { src: [], blocked: [] }; for (const sh of document.styleSheets) { const nd = sh.ownerNode;
  if (nd && nd.tagName === "STYLE") o.src.push({ text: nd.textContent }); else if (sh.href && sh.href.startsWith(location.origin)) o.src.push({ href: sh.href }); else if (sh.href) o.blocked.push(sh.href); } return o; }"""

meta = json.loads((UI / "editor.json").read_text()) if (UI / "editor.json").exists() else {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = C.new_ctx(b, C.DESK, 1, False); page = ctx.new_page()
    def open_editor(persona, theme, handle):
        urllib.request.urlopen(f"{MOCK}/__reset?scenario=public&theme={theme}&persona={persona}&handle={handle}").read()
        page.goto(f"{APP}/mayaframes/bio/pg_maya", wait_until="domcontentloaded")
        try: page.wait_for_load_state("networkidle", timeout=25000)
        except Exception: pass
        page.wait_for_timeout(2500)
    def grab(name, sel):
        g = page.evaluate(JS_EL, sel)
        if not g: print("!! not found", name, sel); return
        (UI / f"ed_{name}.html").write_text(localize(g["html"]), encoding="utf-8")
        meta[name] = {"w": g["w"], "h": g["h"], "htmlClass": g["htmlClass"], "bodyClass": g["bodyClass"]}
        page.locator("body").screenshot(path=str(W / "renders" / f"ed_{name}.png")); print(name, round(g["w"]), "x", round(g["h"]))
    open_editor("raju_six", "citrus", "rajumomos")
    page.add_style_tag(content="*,*::before,*::after{transition:none!important;animation:none!important}")
    grab("rows", "text:https://wa.me/910000000000|https://example.com/raju/special|An embedded map of one location")
    # editor CSS (once)
    o = page.evaluate(JS_CSS); parts = []
    for sitem in o["src"]:
        if "text" in sitem: parts.append(sitem["text"])
        else:
            with urllib.request.urlopen(sitem["href"], timeout=60) as r: t = r.read().decode("utf-8")
            parts.append(re.sub(r"url\(([\x27\"]?)(?!data:|#|https?:)([^\x27\")]+)\1\)", lambda m: "url(" + urllib.parse.urljoin(sitem["href"], m.group(2)) + ")", t))
    s = re.sub(r"/\*[\s\S]*?\*/", "", "\n".join(parts)); ff = re.findall(r"@font-face\s*\{[^}]*\}", s); s = re.sub(r"@font-face\s*\{[^}]*\}", "", s)
    (UI / "editor.css").write_text(localize(rescope(s)), encoding="utf-8")
    extra = [localize("\n".join(ff))] + [localize(google_css(h)) for h in o["blocked"] if "fonts.googleapis" in h]
    with open(UI / "fonts.css", "a", encoding="utf-8") as fh: fh.write("\n" + "\n".join(extra))
    # picker
    page.get_by_text("Add block", exact=False).first.click(); page.wait_for_timeout(1500)
    page.evaluate("() => { const d = document.querySelector('[role=dialog]'); d.querySelectorAll('*').forEach(e => { const cs = getComputedStyle(e); if (cs.overflowY === 'auto' || cs.overflowY === 'scroll') { e.style.maxHeight = 'none'; e.style.overflow = 'visible'; } }); }")
    page.wait_for_timeout(400); grab("picker", "[role=dialog]")
    page.keyboard.press("Escape"); page.wait_for_timeout(800)
    # QR panel
    page.get_by_text("Share", exact=True).first.click(); page.wait_for_timeout(1200)
    page.get_by_text("QR code", exact=False).first.click(); page.wait_for_timeout(1800)
    grab("qr", "text:Print it on packaging|Download SVG")
    (UI / "editor.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    b.close()
