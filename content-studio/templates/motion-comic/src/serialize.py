"""Serialize the REAL linkutm Link in Bio public renderer into static HTML fragments for the HyperFrames film.
For each (name, persona, theme[, faq_open]) it loads http://localhost:3000/mayaframes (mock API fixture), then saves
  film/ui/<name>.html  -> the page DOM (scripts removed, iframes -> placeholders, blocks tagged data-blk="<title>")
  film/ui/page.css     -> the app CSS (html/body/:root selectors re-scoped for a shadow root; @font-face hoisted to fonts.css)
  film/ui/assets/*     -> every image / font the page uses (rewritten to local paths)
and a PNG preview in renders/ui_<name>.png for QA.
Usage: serialize.py [name ...]"""
import json, re, sys, hashlib, pathlib, urllib.request, urllib.parse
from playwright.sync_api import sync_playwright
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
UI = W / "film" / "ui"; AS = UI / "assets"; AS.mkdir(parents=True, exist_ok=True)
APP, MOCK = "http://localhost:3000", "http://localhost:4010"
JOBS = [  # name, persona, theme, faq_open
    ("raju_pre", "raju", "citrus", None),
    ("raju_six", "raju_six", "citrus", None),
] + [(f"look_{t}", "raju_six", t, None) for t in ["golden-hour", "submerged", "chroma-wave", "botanica", "pigment", "sunset", "espresso", "blueprint-grid"]]
def fetch(url):
    """download once, return local relative path"""
    full = urllib.parse.urljoin(APP + "/", url)
    ext = pathlib.Path(urllib.parse.urlparse(full).path).suffix.lower() or ".bin"
    if "/_next/image" in full:
        inner = urllib.parse.parse_qs(urllib.parse.urlparse(full).query).get("url", [""])[0]
        ext = pathlib.Path(urllib.parse.urlparse(inner).path).suffix.lower() or ".jpg"
    name = hashlib.md5(full.encode()).hexdigest()[:12] + ext
    dst = AS / name
    if not dst.exists():
        with urllib.request.urlopen(full, timeout=60) as r: dst.write_bytes(r.read())
    return "ui/assets/" + name

JS_GRAB = r"""() => {
  const out = { css: [], fonts: [], blocked: [] };
  const walk = (rules) => { for (const r of rules) {
    if (r instanceof CSSFontFaceRule) out.fonts.push(r.cssText); else out.css.push(r.cssText); } };
  out.src = []; for (const sh of document.styleSheets) { const nd = sh.ownerNode; if (nd && nd.tagName === "STYLE") out.src.push({ text: nd.textContent }); else if (sh.href && sh.href.startsWith(location.origin)) out.src.push({ href: sh.href }); else if (sh.href) out.blocked.push(sh.href); }
  document.querySelectorAll("link[rel=stylesheet]").forEach(l => { if (!l.href.startsWith(location.origin)) out.blocked.push(l.href); });
  // tag blocks: the stack = parent of the wrapper holding a known block title
  const root = document.body;
  const clone = root.cloneNode(true);
  clone.querySelectorAll("script,noscript,next-route-announcer,nextjs-portal,[data-nextjs-toast],template,.tsqd-parent-container,[class*=tsqd],[aria-label*=evtools],[aria-label*=Tanstack],[id^=__next-build]").forEach(e => e.remove());
  clone.querySelectorAll("iframe").forEach(f => { const d = document.createElement("div"); d.className = f.className + " ph-iframe";
    d.setAttribute("style", f.getAttribute("style") || ""); d.dataset.ph = /maps|map/i.test(f.src + f.title) ? "map" : (/youtube|vimeo|tiktok/.test(f.src) ? "video" : "embed");
    d.dataset.title = f.title || ""; f.replaceWith(d); });
  clone.querySelectorAll("video").forEach(v => { const i = document.createElement("img"); i.className = v.className; i.setAttribute("style", v.getAttribute("style") || "");
    i.src = v.poster || ""; i.dataset.wasVideo = v.currentSrc || v.src; v.replaceWith(i); });
  return { ...out, html: clone.innerHTML, htmlClass: document.documentElement.className, bodyClass: document.body.className,
           htmlStyle: document.documentElement.getAttribute("style") || "", bodyStyle: document.body.getAttribute("style") || "" };
}"""
JS_TAG = r"""(titles) => {
  let n = 0;
  for (const t of titles) {
    const el = [...document.querySelectorAll("body *")].find(e => e.childElementCount === 0 && e.textContent.trim() === t)
            || [...document.querySelectorAll("body *")].find(e => e.textContent.trim().startsWith(t) && e.childElementCount <= 2 && e.textContent.trim().length < t.length + 40);
    if (!el) continue;
    let w = el; while (w.parentElement && w.parentElement.childElementCount < 4) w = w.parentElement;
    w.setAttribute("data-blk", t); n++;
  }
  // header (avatar/name/bio) and the socials row
  const av = document.querySelector("img[alt]"); if (av) { let w = av; while (w.parentElement && w.parentElement.childElementCount < 3) w = w.parentElement; w.setAttribute("data-blk", "__header"); }
  document.querySelectorAll("iframe").forEach(f => { let w = f; while (w.parentElement && w.parentElement.childElementCount < 4) w = w.parentElement; if (!w.dataset.blk) w.setAttribute("data-blk", f.title || "embed"); });
  return n;
}"""
TITLES = ["Today: Night Market, Gate 2", "Menu", "Steamed momos", "Fried momos", "Tandoori momos", "Order on WhatsApp", "Tonight's special: Tandoori momos", "My podcast: Soft Life Sundays", "Codes I use", "Zoya's bridal mehndi ✨", "Join my Sunday letter", "Soft Life Sundays · Ep. 12",
          "Book your bridal date", "How much is bridal mehndi?", "Zoya Mehndi", "Studio · C-Scheme, Jaipur", "Udaipur · Lake Pichola",
          "Where is your kurta from?", "WhatsApp me"]

def rescope(css):
    css = re.sub(r":root\b", ":host", css)
    # html / body as selectors (not inside values) -> wrapper classes
    def fix_sel(m):
        sel = m.group(1)
        sel = re.sub(r"(^|[\s,>+~(])html(?=[\s,.:#\[>+~{)]|$)", r"\1.__html", sel)
        sel = re.sub(r"(^|[\s,>+~(])body(?=[\s,.:#\[>+~{)]|$)", r"\1.__body", sel)
        return sel + "{"
    return re.sub(r"([^{};@][^{};]*?)\{", fix_sel, css)

def localize(text):
    def rep(m):
        u = m.group(2)
        if u.startswith(("data:", "ui/assets/", "#", "%23")): return m.group(0)
        try: return m.group(1) + fetch(u) + m.group(3)
        except Exception as e: print("  !fetch", u[:90], e); return m.group(0)
    text = re.sub(r'(url\((?:&quot;|["\'])?)([^"\')&]+)((?:&quot;|["\'])?\))', rep, text)
    text = re.sub(r'((?:src|poster)=")([^"]+)(")', rep, text)
    text = re.sub(r'(srcset=")[^"]*(")', r'\1\2', text)
    return text

only = set(sys.argv[1:])
BLOCKED = set()
def google_css(href):
    req = urllib.request.Request(href, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"})
    t = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    blocks = re.findall(r"/\*\s*([\w-]+)\s*\*/\s*(@font-face\s*\{[^}]*\})", t)
    keep = [b for sub, b in blocks if sub in ("latin", "latin-ext")] if blocks else re.findall(r"@font-face\s*\{[^}]*\}", t)
    return "\n".join(keep)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 430, "height": 932}, device_scale_factor=2, is_mobile=True, has_touch=True,
                        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1")
    page = ctx.new_page()
    css_saved = False
    meta = json.loads((UI / "pages.json").read_text()) if (UI / "pages.json").exists() else {}
    for name, persona, theme, faq in JOBS:
        if only and name not in only: continue
        urllib.request.urlopen(f"{MOCK}/__reset?scenario=public&theme={theme}&persona={persona}").read()
        page.goto(f"{APP}/mayaframes", wait_until="domcontentloaded")
        try: page.wait_for_load_state("networkidle", timeout=25000)
        except Exception: pass
        page.evaluate("document.fonts.ready.then(() => true)"); page.wait_for_timeout(1500)
        if faq:
            page.get_by_text(faq, exact=True).first.click(); page.wait_for_timeout(700)
        page.add_style_tag(content="*,*::before,*::after{animation-play-state:paused!important;animation-delay:0s!important;transition:none!important}")
        n = page.evaluate(JS_TAG, TITLES)
        page.screenshot(path=str(W / "renders" / f"ui_{name}.png"), full_page=True)
        g = page.evaluate(JS_GRAB)
        html = localize(g["html"])
        (UI / f"{name}.html").write_text(html, encoding="utf-8")
        h = page.evaluate("() => document.documentElement.scrollHeight")
        meta[name] = {"htmlClass": g["htmlClass"], "bodyClass": g["bodyClass"], "htmlStyle": localize(g["htmlStyle"]), "bodyStyle": localize(g["bodyStyle"]), "height": h, "tagged": n, "theme": theme}
        if not css_saved:
            parts = []
            for sitem in g["src"]:
                if "text" in sitem: parts.append(sitem["text"])
                else:
                    with urllib.request.urlopen(sitem["href"], timeout=60) as r: t = r.read().decode("utf-8")
                    base = sitem["href"]
                    t = re.sub(r"url\(([\x27\"]?)(?!data:|#|https?:)([^\x27\")]+)\1\)", lambda m: "url(" + urllib.parse.urljoin(base, m.group(2)) + ")", t)
                    parts.append(t)
            src = "\n".join(parts)
            src = re.sub(r"/\*[\s\S]*?\*/", "", src)
            ff = re.findall(r"@font-face\s*\{[^}]*\}", src); src = re.sub(r"@font-face\s*\{[^}]*\}", "", src)
            (UI / "page.css").write_text(localize(rescope(src)), encoding="utf-8")
            (UI / "fonts.css").write_text(localize("\n".join(ff)), encoding="utf-8")
            css_saved = True
        BLOCKED.update(g["blocked"])
        print(name, "tagged", n, "height", h, "html", len(html))
    gf = []
    for href in sorted(BLOCKED):
        try: gf.append(google_css(href)); print("google css", href[:110])
        except Exception as e: print("  !css", href[:90], e)
    if gf:
        with open(UI / "fonts.css", "a", encoding="utf-8") as fh: fh.write("\n" + localize("\n".join(gf)))
    (UI / "pages.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    b.close()
