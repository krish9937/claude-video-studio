"""Write film/vot.js: film-time anchors (VO + 0.15 s) for the visual beats that hit spoken words."""
import json, pathlib
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
w = json.load(open(W / "audio" / "vo_words.json"))
def at(li, tok, n=1, end=False):
    hits = [x for x in w if x["line"] == li and x["tok"] == tok]
    x = hits[n - 1]; return round((x["t1"] if end else x["t0"]) + 0.15, 3)
def line(li, end=False):
    lt = [x for x in w if x["line"] == li]; return round((lt[-1]["t1"] if end else lt[0]["t0"]) + 0.15, 3)
V = {
    "two": at(0, "two"), "college": at(1, "college"), "office": at(1, "office"), "night": at(1, "night"),
    "L10": line(9), "page": at(9, "page"), "map": at(9, "map"), "menu": at(9, "menu"), "whatsapp": at(9, "whatsapp"),
    "scheduled": at(9, "scheduled"), "six": at(9, "six"),
    "L11": line(10), "edits": at(10, "edits"), "sameqr": at(10, "same", 1), "qr11": at(10, "qr"),
    "tap": at(13, "tap"), "wins": at(13, "wins"),
    "L15": line(14), "looks": at(14, "looks"), "any": at(14, "any"), "ownqr": at(14, "qr"), "even": at(14, "even"), "domain": at(14, "domain"),
    "L16": line(15), "lib": at(15, "link", 2), "linkutm": at(15, "linkutm"), "claim": at(15, "claim"), "name": at(15, "name"),
}
(W / "film" / "vot.js").write_text("window.VOT=" + json.dumps(V) + ";", encoding="utf-8")
print(json.dumps(V, indent=0))
