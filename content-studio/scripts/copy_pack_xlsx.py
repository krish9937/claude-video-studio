"""Reel copy pack -> Excel (house format, social-copy-playbook.md section 10).

Usage:  python copy_pack_xlsx.py videos.json "OUT.xlsx" [--wps 2.4]

videos.json = a list of objects:
  topic, news_date, cover,
  script_lines: ["spoken line", ...]   (timings are added: "line (0.0 - 3.6s)")
  onscreen: "beat 1 / beat 2 / ..."     (optional)
  funny, yt_title, yt_desc, yt_hashtags, ig_caption, ig_hashtags,
  yt_keywords: ["kw", ...], ig_keywords: ["kw", ...]   (written as ONE list: [kw 1, kw 2, kw 3])

Checks (printed; exit code 1 if any FAIL): plain ASCII, script lines <= 12 words, YouTube 3 hashtags incl. #shorts,
Instagram <= 5 hashtags, Instagram caption line 1 < 125 chars, YouTube title 40-70 chars (warn),
no "source" in posted copy, duration 30-60 s (warn).
"""
import json, re, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side

WORD = re.compile(r"[A-Za-z0-9']+")


def timed(lines, wps):
    t, out = 0.0, []
    for ln in lines:
        d = max(1.2, round(len(WORD.findall(ln)) / wps + 0.15, 1))
        out.append("%s (%.1f - %.1fs)" % (ln, t, t + d))
        t = round(t + d, 1)
    return out, t


def main():
    args = sys.argv[1:]
    wps = 2.4
    if "--wps" in args:
        i = args.index("--wps"); wps = float(args[i + 1]); del args[i:i + 2]
    src, out = args
    videos = json.load(open(src, encoding="utf-8"))
    fails = 0

    def check(ok, msg, hard=True):
        nonlocal fails
        if not ok:
            print(("FAIL " if hard else "warn ") + msg)
            fails += hard

    for n, v in enumerate(videos, 1):
        lines, dur = timed(v["script_lines"], wps)
        v["script"] = "\n".join(lines) + ("\n\nON-SCREEN: " + v["onscreen"] if v.get("onscreen") else "")
        v["duration"] = "about %d s" % round(dur)
        v["yt_kw"] = "[" + ", ".join(v["yt_keywords"]) + "]"
        v["ig_kw"] = "[" + ", ".join(v["ig_keywords"]) + "]"
        tag = "#%d " % n
        for ln in v["script_lines"]:
            check(len(WORD.findall(ln)) <= 12, tag + "line > 12 words: " + ln)
        yh, ih = v["yt_hashtags"].split(), v["ig_hashtags"].split()
        check(len(yh) == 3 and "#shorts" in yh, tag + "YouTube needs exactly 3 hashtags incl. #shorts")
        check(len(ih) <= 5, tag + "Instagram hashtags %d > 5 (hard limit)" % len(ih))
        check(len(v["ig_caption"].split("\n")[0]) < 125, tag + "IG caption line 1 >= 125 chars")
        check(40 <= len(v["yt_title"]) <= 70, tag + "YT title %d chars (aim 50-70)" % len(v["yt_title"]), hard=False)
        check(30 <= dur <= 60, tag + "duration %.1f s outside 30-60" % dur, hard=False)
        for k in ("yt_desc", "ig_caption"):
            check("source" not in v[k].lower(), tag + k + " mentions a source (not allowed in posted copy)")
        for k, val in v.items():
            if isinstance(val, str):
                check(all(ord(c) < 128 for c in val), tag + "non-ASCII in " + k)
        print(tag + v["duration"] + " | title %d | ig line1 %d" % (len(v["yt_title"]), len(v["ig_caption"].split("\n")[0])))

    cols = [("#", 5, None), ("Topic", 22, "topic"), ("News date", 18, "news_date"), ("Duration", 11, "duration"),
            ("Cover text", 20, "cover"), ("Script (with timings)", 70, "script"), ("Funny lines", 30, "funny"),
            ("YouTube title", 34, "yt_title"), ("YouTube description", 70, "yt_desc"),
            ("YouTube hashtags", 22, "yt_hashtags"), ("YouTube keywords", 50, "yt_kw"),
            ("Instagram caption", 50, "ig_caption"), ("Instagram hashtags", 40, "ig_hashtags"),
            ("Instagram keywords", 45, "ig_kw")]
    wb = Workbook(); ws = wb.active; ws.title = "Reels"
    side = Side(style="thin", color="D1D5DB"); border = Border(left=side, right=side, top=side, bottom=side)
    for c, (name, w, _) in enumerate(cols, 1):
        cell = ws.cell(row=1, column=c, value=name)
        cell.font = Font(bold=True, color="FFFFFF"); cell.fill = PatternFill("solid", fgColor="1F2937")
        cell.alignment = Alignment(wrap_text=True, vertical="center"); cell.border = border
        ws.column_dimensions[cell.column_letter].width = w
    ws.row_dimensions[1].height = 30; ws.freeze_panes = "C2"
    for r, v in enumerate(videos, 2):
        for c, (_, _, k) in enumerate(cols, 1):
            cell = ws.cell(row=r, column=c, value=r - 1 if k is None else v.get(k, ""))
            cell.alignment = Alignment(wrap_text=True, vertical="top"); cell.border = border
        ws.row_dimensions[r].height = 409
    wb.save(out)
    print("saved", out, "| hard fails:", fails)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
