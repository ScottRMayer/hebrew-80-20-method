#!/usr/bin/env python3
"""Assemble the interactive single-file HTML app from section fragments."""
import glob, os, re, json, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SECT = os.path.join(HERE, "sections")
APP  = os.path.join(HERE, "app")

def clean_tags(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()

def build_views():
    views = []
    for f in sorted(glob.glob(os.path.join(SECT, "*.html"))):
        name = os.path.basename(f)
        src = open(f, encoding="utf-8").read()
        # skip print-only cover + TOC (sidebar replaces TOC)
        if name.startswith("000-") or name.startswith("020-"):
            continue
        sid = None
        m = re.search(r'<section[^>]*id="([^"]+)"', src)
        if m: sid = m.group(1)

        dm = re.search(r"day(\d+)\.html$", name)
        if dm:
            n = int(dm.group(1))
            wk = re.search(r"Week (\d+)", src)
            focus = re.search(r'class="day-focus">(.*?)</div>', src, re.S)
            badge = "tutor" if "wk tutor" in src else ("mock" if "wk mock" in src else "day")
            # turn the static weekday/study-day line into a live, datable span
            src = re.sub(
                r"<br>\s*([^<]*?Study day \d+ of 78)\s*</div>",
                lambda mm: '<br><span class="daydate" data-day="%d">%s</span></div>' % (n, mm.group(1).strip()),
                src, count=1)
            views.append({
                "slug": "day%d" % n, "type": "day", "day": n,
                "week": int(wk.group(1)) if wk else None, "badge": badge,
                "title": "Day %d" % n,
                "subtitle": clean_tags(focus.group(1)) if focus else "",
                "html": src})
            continue

        if "part" in name:
            pn = int(re.search(r"part(\d)", name).group(1))
            h2 = re.search(r"<h2[^>]*>(.*?)</h2>", src, re.S)
            views.append({"slug": "part%d" % pn, "type": "part", "part": pn,
                          "title": clean_tags(h2.group(1)) if h2 else "Part", "html": src})
            continue

        if name.startswith("190-"):  # gauntlet
            src = re.sub(r'(<span class="wk mock">THE GAUNTLET</span>)<br>',
                         r'\1<br><span class="daydate" data-day="90" data-gauntlet="1"></span><br>',
                         src, count=1)
            views.append({"slug": "gauntlet", "type": "gauntlet", "day": 90,
                          "title": "Day 90 — The Gauntlet", "badge": "mock", "html": src})
            continue

        if name.startswith("010-"):  # copyright / about
            src = src.replace('<div style="height:150mm"></div>', "")
            views.append({"slug": "about", "type": "about", "title": "About This Book", "html": src})
            continue

        if "appendix" in name or name.startswith("260-"):
            h2 = re.search(r"<h2[^>]*>(.*?)</h2>", src, re.S)
            kick = re.search(r'chap-kicker">([^<]+)</div>', src)
            views.append({"slug": sid, "type": "ref",
                          "title": clean_tags(h2.group(1)) if h2 else name,
                          "kicker": clean_tags(kick.group(1)) if kick else "", "html": src})
            continue

        # remaining 030-070 front chapters
        h2 = re.search(r"<h2[^>]*>(.*?)</h2>", src, re.S)
        views.append({"slug": sid or name[:3], "type": "start",
                      "title": clean_tags(h2.group(1)) if h2 else name, "html": src})
    return views

def main(out):
    views = build_views()
    css = open(os.path.join(APP, "style-screen.css"), encoding="utf-8").read()
    js  = open(os.path.join(APP, "app.js"), encoding="utf-8").read()
    data = json.dumps(views, ensure_ascii=False).replace("</", "<\\/")

    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The 80/20 Hebrew Method</title>
<style>
""" + css + """
</style>
</head>
<body>
<div id="topbar">
  <button class="burger" id="burger" aria-label="Menu">☰</button>
  <span class="tt" id="topTitle">The 80/20 Hebrew Method</span>
</div>
<div id="scrim"></div>
<div id="shell">
  <aside id="sidebar">
    <div class="sb-brand">
      <a href="#home" style="text-decoration:none;color:inherit;display:block">
        <div class="t">The 80/20 Hebrew Method</div>
        <div class="s">Hebrew in 90 Days</div>
      </a>
    </div>
    <div class="sb-start">
      <label for="startInput">Your start date (a Sunday)</label>
      <input type="date" id="startInput">
      <button class="today-btn" id="todayBtn">Go to today's lesson</button>
      <div class="hint" id="startHint"></div>
    </div>
    <div class="sb-search">
      <input type="search" id="searchBox" placeholder="Search days &amp; references…">
    </div>
    <div class="sb-progress">
      <div class="bar" id="progbar"><i></i></div>
      <div class="lbl" id="proglbl"></div>
    </div>
    <nav class="sb-nav" id="nav"></nav>
  </aside>
  <main id="content">
    <div class="wrap" id="content-inner"></div>
  </main>
</div>
<script id="viewdata" type="application/json">""" + data + """</script>
<script>
""" + js + """
</script>
</body>
</html>
"""
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out, os.path.getsize(out), "bytes;", len(views), "views")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "app.html")
    main(out)
