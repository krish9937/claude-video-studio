"""Make word-locked SFX cues in mix.py read film/vot.js (so any voice change keeps SFX on the visual hits)."""
import re, pathlib
p = pathlib.Path(r"E:\video studio and claude work\work\momo-comic\src\mix.py"); s = p.read_text(encoding="utf-8")
if "VOT =" not in s:
    s = s.replace("CUES = [", 'import json as _j\nVOT = _j.loads(pathlib.Path(r"E:\\video studio and claude work\\work\\momo-comic\\film\\vot.js").read_text(encoding="utf-8")[len("window.VOT="):-1])\nCUES = [', 1)
R = {'("pop", 38.28, .55)': '("pop", VOT["map"], .55)', '("pop", 39.60, .55)': '("pop", VOT["menu"], .55)',
     '("pop", 40.84, .55)': '("pop", VOT["whatsapp"], .55)', '("pop", 44.17, .6)': '("pop", VOT["six"], .6)',
     '("pop", 46.31, .45)': '("pop", VOT["edits"], .45)', '("slap", 47.72, .55)': '("slap", VOT["qr11"], .55)',
     '("pow", 57.14, .75)': '("pow", VOT["wins"], .75)', '("whoosh3", 60.50, .45)': '("whoosh3", VOT["any"] - 0.05, .45)',
     '("pop", 60.82, .4), ("pop", 60.90, .4), ("pop", 60.98, .4), ("pop", 61.06, .4)':
         '("pop", VOT["any"] + 0.25, .4), ("pop", VOT["any"] + 0.33, .4), ("pop", VOT["any"] + 0.41, .4), ("pop", VOT["any"] + 0.49, .4)',
     '("whoosh1", 62.21, .5)': '("whoosh1", VOT["ownqr"] - 0.45, .5)', '("pop", 62.66, .55)': '("pop", VOT["ownqr"], .55)',
     '("pop", 64.89, .5)': '("pop", VOT["domain"] + 0.25, .5)', '("pow", 68.74, .35)': '("pow", VOT["lib"] + 0.08, .35)',
     '("pop", 71.42, .6)': '("pop", VOT["name"] - 0.06, .6)'}
miss = [k for k in R if k not in s]
for k, v in R.items(): s = s.replace(k, v)
p.write_text(s, encoding="utf-8"); print("missed:", miss)
