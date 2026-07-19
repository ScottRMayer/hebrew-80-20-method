# The 80/20 Hebrew Method — Cursive Handwriting Workbook v2 (clean rebuild)
# Fixed three-line ruling (solid top / DOTTED mid / solid base), Ktav Yad CLM models,
# glyph-composed Hebrew everywhere (single rendering path), by-construction pagination.
import weasyprint, sys, json, base64, math, os
from fontTools.ttLib import TTFont

S = json.load(open("strokes.json"))
ALL = list("אבגדהוזחטיכךלמםנןסעפףצץקרשת")
IDX = {ch: i for i, ch in enumerate(ALL)}
PAD = 46
BODY_PX = S["ח"]["base"] - PAD            # letter body in glyph px
_f = TTFont(os.path.expanduser("~/.fonts/KtavYadCLM-Bold.ttf"))
_cmap, _hmtx, _upm = _f.getBestCmap(), _f["hmtx"], _f["head"].unitsPerEm
ADV = {ch: _hmtx[_cmap[ord(ch)]][0] / float(_upm) for ch in ALL}

NAVY, BLUE, LB, LB2 = "#16324f", "#3a6ea5", "#dbe8f6", "#eef3fa"
GRAY, LINE_LT, GREEN, RED = "#8a97a6", "#d8dee6", "#2e7d4f", "#a63a4f"

# ---- fixed ruling geometry (design spec) ----
GEO = {1: dict(body=36, asc=36, dsc=45), 2: dict(body=30, asc=30, dsc=38), 3: dict(body=24, asc=24, dsc=30)}
for g in GEO.values():
    g["row"] = g["asc"] + g["body"] + g["dsc"]
ROW_GAP = 4

NAMES = {"א":("alef","' — silent catch"),"ב":("bet / vet","b / v"),"ג":("gimel","g"),
"ד":("dalet","d"),"ה":("he","h"),"ו":("vav","v · o · u"),"ז":("zayin","z"),
"ח":("khet","kh (loch)"),"ט":("tet","t"),"י":("yod","y · i · e"),"כ":("kaf / khaf","k / kh"),
"ך":("khaf sofit","kh — final"),"ל":("lamed","l"),"מ":("mem","m"),"ם":("mem sofit","m — final"),
"נ":("nun","n"),"ן":("nun sofit","n — final"),"ס":("samekh","s"),"ע":("ayin","' — a small catch"),
"פ":("pe / fe","p / f"),"ף":("fe sofit","f — final"),"צ":("tzadi","tz"),"ץ":("tzadi sofit","tz — final"),
"ק":("kuf","k"),"ר":("resh","r"),"ש":("shin / sin","sh / s"),"ת":("tav","t")}

# curriculum (expert panel; words use only letters taught so far; course-vocab first)
DAYS = [
 dict(n=1, letters="יון", title="Three lengths of one stroke", words=[],
      tip="All three are the same straight downstroke — only the length changes. Yod hangs high, vav reaches the baseline, final nun dives far below it.", warm=None),
 dict(n=2, letters="רדכ", cousins="ך", title="The curve family",
      words=[("כן","ken","yes"),("יד","yad","hand"),("דרך","DErekh","way / road")],
      tip="Resh and dalet both start with a top bar — dalet adds a little curl-back at the corner. Khaf is one smooth c-curve; its final form ך takes the same start and plunges straight down.", warm="ו"),
 dict(n=3, letters="נגז", title="Hooks and tails",
      words=[("גן","gan","garden"),("דג","dag","fish"),("גזר","GEzer","carrot")],
      tip="Nun's tail dives below the line — that dip is real cursive, seen in every Israeli hand. Gimel starts at its little top tick and flows down in one motion.", warm="כ"),
 dict(n=4, letters="חת", title="The twins: khet and tav",
      words=[("חג","khag","holiday"),("תור","tor","turn / queue"),("יחד","YAkhad","together")],
      tip="Master khet fully before touching tav. Then write tav as “khet plus a foot” — the little bottom-left flick dips just below the line, and it's the only difference readers can see.", warm="נ"),
 dict(n=5, letters="בל", title="Flat base, high flyer",
      words=[("לב","lev","heart"),("בית","BAyit","house / home"),("גדול","gadol","big")],
      tip="Bet ends on a flat base — that base is what separates it from khaf. Lamed climbs far above the top line, and it's the only letter written bottom-to-top.", warm="ח"),
 dict(n=6, checkpoint=1, title="Week 1 checkpoint",
      words=[("כן","ken","yes"),("בית","BAyit","house")],
      review="יונרדכךנגזחתבל", tip=None, warm=None),
 dict(n=7, letters="הק", title="Two-stroke letters",
      words=[("זה","ze","this"),("תודה","toda","thanks"),("חבר","khaver","friend"),("ילדה","yalda","girl")],
      tip="He is two parts: the big shape first, then the small left leg — leave the gap. Kuf too: bowl first, then the long descender that drops far below the line.", warm="ר"),
 dict(n=8, letters="סט", title="Round forms",
      words=[("טוב","tov","good"),("בסדר","beSEder","okay / fine"),("סליחה","slikha","sorry"),("קטן","katan","small")],
      tip="Samekh is a closed ring drawn clockwise from the top. Tet stays open and its tail climbs above the top line.", warm="כ"),
 dict(n=9, letters="מם", title="Mem and its final",
      words=[("מה","ma","what"),("מי","mi","who"),("מים","MAyim","water"),("מקום","makom","place")],
      tip="Regular mem is a zigzag like a mirrored N. Final mem ם closes into a ring and finishes down its little left tail.", warm="ס"),
 dict(n=10, letters="פצ", cousins="ףץ", title="Spirals and threes",
      words=[("פה","po","here"),("יפה","yafe","pretty / nice"),("צריך","tzarikh","need"),("קפה","kafe","coffee")],
      extra=[("סוף","sof","end"),("כסף","KEsef","money"),("מיץ","mitz","juice")],
      tip="Pe spirals inward — outer loop first, small curl last. Tzadi is a 3 plus a sweeping second-stroke tail. Both finals ף ץ sweep up ABOVE the top line — no downward tail, the opposite of print.", warm="ט"),
 dict(n=11, letters="שע", title="Shin and ayin",
      words=[("שלום","shalom","hello / peace"),("שם","shem","name"),("יש","yesh","there is"),("עברית","ivrit","Hebrew")],
      tip="Shin is one flowing stroke that starts at its middle bar. Today you can finally write שלום.", warm="פ"),
 dict(n=12, letters="א", checkpoint=2, title="Alef — the capstone",
      words=[("אני","ani","I"),("לא","lo","no"),("אמא","Ima","mom"),("אבא","Aba","dad")],
      tip="Alef is two strokes: the arc first, then the tall line across it — the slash rises above the top line.", warm="ע"),
 dict(n=13, app=True, title="Building longer words",
      words=[("בבקשה","bevakasha","please"),("משפחה","mishpakha","family"),("איפה","EIfo","where"),("עבודה","avoda","work / job")],
      tip="Say each word aloud syllable by syllable as you write it. Letter sizes should stay even from first letter to last.", warm="א"),
 dict(n=14, app=True, title="Spacing and rhythm",
      words=[("תודה רבה","toda raba","thanks a lot"),("מה נשמע","ma nishma","how's it going?"),("בוקר טוב","BOker tov","good morning"),("כל יום","kol yom","every day")],
      tip="Letters in a word sit close but never touch — Hebrew cursive has no connections. Leave a full finger-width between words.", warm="ש"),
 dict(n=15, app=True, title="Phrases from the course",
      words=[("קוראים לי","kor'im li","my name is…"),("נעים מאוד","na'im me'od","nice to meet you"),("אני לומד עברית","ani lomed ivrit","I'm learning Hebrew"),("יש לי חבר","yesh li khaver","I have a friend")],
      tip="Write the phrase once slowly, once at natural speed. The second one is the real test.", warm="ק"),
 dict(n=16, app=True, title="Speed day",
      words=[("שלום","shalom","hello"),("תודה","toda","thanks"),("בסדר","beSEder","okay"),("אני","ani","I")],
      tip="Set a timer: 60 seconds per line, as many legible repeats as you can. Legible beats pretty — speed exposes which letters wobble.", warm="ו"),
 dict(n=17, clinic=True, title="Legibility clinic",
      tip="Surgery on your five weakest letters from the Day 12 checkpoint. Alternate look-alike pairs until a stranger could tell them apart.", warm="י"),
 dict(n=18, final=True, title="Final: write like an Israeli", tip=None, warm=None),
]
def week_of(n): return 1 if n <= 6 else (2 if n <= 12 else 3)

# ================= rendering primitives =================
_png_cache = {}
def png64(ch):
    if ch not in _png_cache:
        _png_cache[ch] = base64.b64encode(open(f"glyph_{IDX[ch]:02d}.png","rb").read()).decode()
    return _png_cache[ch]

def _arrowheads(pts, n):
    cum = [0.0]
    for a, b in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(b[0]-a[0], b[1]-a[1]))
    total = cum[-1]
    if total < 1: return ""
    out = []
    for f in ([0.55] if n == 1 else [0.42, 0.9]):
        d = f * total
        i = max(1, next((k for k, c in enumerate(cum) if c >= d), len(cum)-1))
        a, b = pts[i-1], pts[i]
        seg = math.hypot(b[0]-a[0], b[1]-a[1]) or 1
        t = (d - cum[i-1]) / seg
        px, py = a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])
        ux, uy = (b[0]-a[0])/seg, (b[1]-a[1])/seg
        s = 30
        out.append('<polygon points="{:.0f},{:.0f} {:.0f},{:.0f} {:.0f},{:.0f}"/>'.format(
            px+ux*s*0.7, py+uy*s*0.7,
            px-ux*s*0.45-uy*s*0.42, py-uy*s*0.45+ux*s*0.42,
            px-ux*s*0.45+uy*s*0.42, py-uy*s*0.45-ux*s*0.42))
    return "".join(out)

def glyph_svg(ch, arrows=True, dots=True):
    d = S[ch]
    r = max(10, min(17, int(0.045 * max(d["w"], d["h"]))))
    parts = []
    for si, st in enumerate(d["strokes"]):
        col = [NAVY, BLUE][min(si, 1)]
        pl = " ".join(f"{p[0]:.0f},{p[1]:.0f}" for p in st)
        parts.append(f'<g fill="{col}"><polyline points="{pl}" fill="none" stroke="{col}" '
                     f'stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
        if arrows: parts.append(_arrowheads(st, 1 if len(st) < 14 else 2))
        if dots: parts.append(f'<circle cx="{st[0][0]:.0f}" cy="{st[0][1]:.0f}" r="{r}" fill="{[GREEN,RED][min(si,1)]}"/>')
        parts.append("</g>")
    return f'<svg viewBox="0 0 {d["w"]} {d["h"]}" preserveAspectRatio="none">{"".join(parts)}</svg>'

def glyph_on_row(ch, week, right, arrows=False, dots=False):
    """One glyph placed on a ruled row: baseline sits exactly on the base line."""
    g, d = GEO[week], S[ch]
    sc = g["body"] / float(BODY_PX)
    w, h = d["w"]*sc, d["h"]*sc
    top = (g["asc"] + g["body"]) - d["base"]*sc
    svg = glyph_svg(ch, arrows, dots) if arrows or dots else ""
    return (f'<div class="olg" style="width:{w:.1f}pt;height:{h:.1f}pt;top:{top:.1f}pt;right:{right:.1f}pt">'
            f'<img src="data:image/png;base64,{png64(ch)}"/>{svg}</div>')

def word_on_row(he, week, right):
    """Compose a word glyph-by-glyph (RTL) with true font advances."""
    g = GEO[week]
    fs = g["body"] / (BODY_PX / 420.0)   # pt per em
    out, cur = [], right
    for c in he:
        if c == " ":
            cur += 0.38 * fs; continue
        if c not in S: continue
        d = S[c]
        sc = g["body"] / float(BODY_PX)
        ink_w = (d["w"] - 2*PAD) * sc
        adv = ADV[c] * fs
        pad_pt = PAD * sc
        out.append(glyph_on_row(c, week, cur - pad_pt + (adv - ink_w) / 2.0))
        cur += adv + 0.06 * fs
    return "".join(out), cur - right

def rrow(week, inner=""):
    g = GEO[week]
    return (f'<div class="rr" style="height:{g["row"]}pt">'
            f'<div class="rl rtop" style="top:{g["asc"]}pt"></div>'
            f'<div class="rl rmid" style="top:{g["asc"] + g["body"]/2.0:.1f}pt"></div>'
            f'<div class="rl rbase" style="top:{g["asc"] + g["body"]}pt"></div>{inner}</div>')

def slab(txt): return f'<div class="slab">{txt}</div>'

def drill_adv(ch, fs, mult=1.35):
    return max(ADV[ch], 0.5) * fs * mult

def trace_glyphs(ch, week, n, start_right=24, lead_arrows=0):
    """n glyphs across the row, first `lead_arrows` get arrow+dot treatment."""
    g = GEO[week]
    fs = g["body"] / (BODY_PX / 420.0)
    adv = drill_adv(ch, fs)
    out, cur = [], start_right
    for k in range(n):
        out.append(glyph_on_row(ch, week, cur, arrows=(k < lead_arrows), dots=(k < lead_arrows)))
        cur += adv
        if cur > 525 - 40: break
    return "".join(out)

def fit_count(ch, week, start_right=24, spacing=1.35):
    g = GEO[week]
    fs = g["body"] / (BODY_PX / 420.0)
    adv = drill_adv(ch, fs, spacing)
    return max(2, int((525 - start_right - 30) // adv))

def diagram_box(ch, box=36):
    d = S[ch]
    sc = min(box/float(d["w"]), box/float(d["h"]))
    w, h = d["w"]*sc, d["h"]*sc
    return (f'<div class="diag" style="width:{w:.0f}pt;height:{h:.0f}pt">'
            f'<img src="data:image/png;base64,{png64(ch)}"/>{glyph_svg(ch, True, True)}</div>')

def print_key(ch):
    return f'<div class="rkey">{ch}</div>'

def tip_strip(txt):
    return f'<div class="tip"><span class="tk">TIP</span>{txt}</div>' if txt else ""

def win_line():
    return ('<div class="win"><span class="wk">☐ trace</span><span class="wk">☐ copy</span>'
            '<span class="wk">☐ from memory</span><span class="wlab">Today\'s win:</span>'
            '<span class="wline"></span></div>')

def day_header(d):
    week = week_of(d["n"])
    chips = "".join(f'<div class="chip"><div class="chip-c">{c}</div><div class="chip-p">{c}</div></div>'
                    for c in d.get("letters", "") + d.get("cousins", ""))
    dots = "".join(f'<span class="pd {"pf" if k < d["n"] else ""}"></span>' for k in range(18))
    return (f'<table class="dhead"><tr>'
            f'<td class="db-c"><div class="dbadge"><div class="dl">DAY</div><div class="dn">{d["n"]:02d}</div></div></td>'
            f'<td><div class="dwk">WEEK {week} · {d["title"].upper()}</div>'
            f'<div class="dchips" dir="rtl">{chips}</div></td>'
            f'<td class="dd-c"><div class="ddate">Date ______________</div><div class="pdots">{dots}</div></td>'
            f'</tr></table>')

def warm_row(ch, week):
    if not ch: return ""
    return slab("WARM-UP — loose wrist, half pressure") + rrow(week, trace_glyphs(ch, week, fit_count(ch, week, spacing=1.2), 24))

def teach_block(ch, week, cousin=False):
    name, sound = NAMES[ch]
    two = len(S[ch]["strokes"]) > 1
    note = "two strokes — green dot, then red" if two else "one stroke — start at the green dot"
    intro = (f'<table class="lintro"><tr><td class="li-d">{diagram_box(ch, 36)}</td>'
             f'<td class="li-t"><b>{name}</b> · {sound}<br/><span class="li-n">{note}</span></td>'
             f'<td class="li-p"><span class="prn">{ch}</span><div class="li-pl">PRINT</div></td></tr></table>')
    g = GEO[week]
    fs = g["body"] / (BODY_PX / 420.0)
    model_adv = drill_adv(ch, fs, 1.5)
    n_tr = fit_count(ch, week, start_right=24 + 2*model_adv)
    watch = (trace_glyphs(ch, week, 2, 24, lead_arrows=1)
             .replace('right:24.0pt', 'right:24.0pt')  # first two are models w/ dot; arrows on first
             + trace_glyphs(ch, week, n_tr, 24 + 2*model_adv))
    rows = [slab("WATCH &amp; TRACE — start at the dot, follow the arrows, then keep going"),
            rrow(week, watch)]
    if cousin:
        rows += [slab("COPY — one model, then from memory"),
                 rrow(week, trace_glyphs(ch, week, 1, 24) + print_key(ch))]
    else:
        rows += [slab("COPY — two models, then on your own"),
                 rrow(week, trace_glyphs(ch, week, 2, 24) + print_key(ch)),
                 slab("FROM MEMORY — no peeking"),
                 rrow(week, print_key(ch))]
    return f'<div class="teach">{intro}{"".join(rows)}</div>'

def word_unit(he, tl, en, week, reps=2):
    g = GEO[week]
    models, used = word_on_row(he, week, 24)
    second, _ = word_on_row(he, week, 24 + used + 30)
    inner = models + (second if reps == 2 and (24 + 2*used + 30) < 380 else "")
    cap = f'<div class="wcap"><span class="prn">{he}</span> <b class="tl">{tl}</b> — {en}</div>'
    return cap + rrow(week, inner)

# ================= page builders =================
PB = '<div class="pb"></div>'

def review_row(letters, week):
    g = GEO[week]
    fs = g["body"] / (BODY_PX / 420.0)
    out, cur = [], 24
    for c in letters:
        out.append(glyph_on_row(c, week, cur))
        cur += drill_adv(c, fs, 1.8)
        if cur > 525 - 60: break
    return slab("REVIEW — yesterday + one old friend") + rrow(week, "".join(out))

def letters_day(d):
    week = week_of(d["n"])
    letters = list(d.get("letters", ""))
    cousins = list(d.get("cousins", ""))
    pages = []
    first = day_header(d) + warm_row(d.get("warm"), week) + teach_block(letters[0], week)
    pages.append(first)
    for ch in letters[1:]:
        pages.append(teach_block(ch, week))
    prev = "".join(letters)
    rev = review_row(prev + cousins_str(d), week)
    rev_used = False
    if cousins:
        cpage = "".join(teach_block(c, week, cousin=True) for c in cousins)
        if len(cousins) == 1:
            cpage += rev; rev_used = True
        pages.append(cpage)
    words = "".join(word_unit(*w, week) for w in d.get("words", []))
    tail = '<div class="tailgrp">' + tip_strip(d.get("tip")) + win_line() + '</div>'
    if d.get("words"):
        body = '' if rev_used else rev
        pages.append('<h3 class="ph">PRACTICE — review, then real words</h3>' + body + words + tail)
    else:
        pages[-1] = pages[-1] + rev + tail
    if d.get("extra"):
        drill = "".join(word_unit(*w, week) for w in d["extra"])
        pages.append('<h3 class="ph">FINALS DRILL — final forms live only at the end of a word</h3>' + drill)
    return PB.join(pages)

def cousins_str(d): return d.get("cousins", "")

def checkpoint_day(d):
    week = week_of(d["n"])
    out = [day_header(d)]
    if d.get("letters"):  # day 12: alef capstone first
        out.append(warm_row(d.get("warm"), week))
        out.append(teach_block(d["letters"][0], week))
        out.append(PB)
    letters = list(d.get("review", "")) if d["n"] == 6 else ALL
    cells = []
    for c in letters:
        cells.append(f'<td class="ck"><span class="ckg">{c}</span>'
                     f'<div class="ckr"><span class="ckc"></span><span class="ckc"></span><span class="ckc"></span></div></td>')
    rows, per = [], 9
    for k in range(0, len(cells), per):
        row = cells[k:k+per]
        while len(row) < per: row.append('<td class="ck cke"></td>')
        rows.append("<tr>" + "".join(row) + "</tr>")
    grid = (slab("RATE EVERY LETTER — fill one dot: easy · okay · hard")
            + f'<table class="ckgrid" dir="rtl">{"".join(rows)}</table>')
    words = "".join(word_unit(*w, week) for w in d.get("words", []))
    if d["n"] == 12:
        head = '<h3 class="ph">CHECKPOINT — all 27 letters</h3>'
    else:
        head = ""
    if d["n"] == 6:
        tail = ('<div class="tailgrp">' + slab("COPY A LINE, THEN CIRCLE YOUR THREE WEAKEST LETTERS")
                + rrow(week)
                + '<div class="wcap">Confidence today: <span class="c5">① ② ③ ④ ⑤</span> · Still fuzzy: '
                  '<span class="wline" style="width:170pt"></span></div>' + win_line() + '</div>')
    else:
        tail = ('<div class="tailgrp">'
                + '<div class="wcap"><b>Circle your three weakest letters in the grid above</b> — they feed Day 13. '
                  'Confidence today: <span class="c5">① ② ③ ④ ⑤</span> · Still fuzzy: '
                  '<span class="wline" style="width:140pt"></span></div>' + win_line() + '</div>')
    out.append(head + grid + slab("FROM MEMORY — write each word without looking back") + words + tail)
    return "".join(out)

def app_day(d):
    week = 3
    words = "".join(word_unit(*w, week) for w in d["words"])
    tail = '<div class="tailgrp">' + tip_strip(d.get("tip")) + win_line() + '</div>'
    return day_header(d) + warm_row(d.get("warm"), week) + words + tail

def clinic_day(d):
    week = 3
    pairs = [("ח","ת"), ("ס","ם"), ("כ","ב"), ("י","ן")]
    out = [day_header(d),
           slab("MY FIVE WEAKEST (copy from Day 12): ____ ____ ____ ____ ____"), rrow(week)]
    for a, b in pairs:
        g = GEO[week]; fs = g["body"]/(BODY_PX/420.0)
        seq, cur = [], 24
        for c in (a+b)*3:
            seq.append(glyph_on_row(c, week, cur)); cur += drill_adv(c, fs, 1.7)
        out.append(slab(f"CONTRAST — {NAMES[a][0]} vs {NAMES[b][0]}: keep the difference obvious"))
        out.append(rrow(week, "".join(seq)))
    out.append('<div class="tailgrp">' + tip_strip(d.get("tip")) + win_line() + '</div>')
    return "".join(out)

def final_day(d):
    week = 3
    sents = ["שלום! קוראים לי ____.", "אני גר בעיר.", "אני לומד עברית.", "יש לי חבר טוב. תודה!"]
    translit = "shalom! kor'im li ____. ani gar ba-ir. ani lomed ivrit. yesh li khaver tov. toda!"
    out = [day_header(d), slab("THE PASSAGE — read, then copy each sentence onto its own line")]
    out.append(f'<div class="passage" dir="rtl">{"<br/>".join(sents)}</div>')
    out.append(f'<div class="wcap"><i>{translit}</i></div>')
    for s in sents:
        out.append(rrow(week))
    out.append('<div class="tailgrp">'
               + slab("SCORE — 1-5 each: shapes · sizing · spacing · right-to-left flow")
               + '<div class="wcap">Shapes ①②③④⑤ &nbsp; Sizing ①②③④⑤ &nbsp; Spacing ①②③④⑤ &nbsp; Flow ①②③④⑤'
                 ' &nbsp;→&nbsp; Now flip back to Day 1 and enjoy the difference.</div>' + win_line() + '</div>')
    return "".join(out)

def day_pages(d):
    if d.get("checkpoint"): return checkpoint_day(d)
    if d.get("app"): return app_day(d)
    if d.get("clinic"): return clinic_day(d)
    if d.get("final"): return final_day(d)
    return letters_day(d)

# ================= front & back matter =================
def cover():
    strip, cur = [], 0
    g = GEO[2]; fs = g["body"]/(BODY_PX/420.0)
    return ('<div class="cover"><div class="kicker">THE 80/20 HEBREW METHOD · COMPANION WORKBOOK</div>'
            '<h1>Cursive Handwriting<br/>Workbook</h1>'
            '<div class="hebig" dir="rtl">כתב יד</div>'
            '<div class="sub">Learn ktav yad — the Hebrew Israelis actually write —<br/>'
            'in 18 guided sessions. Ten minutes a day, stroke by stroke.</div>'
            '<div class="cstrip" dir="rtl">אבגדהוזחטיכךלמםנןסעפףצץקרשת</div>'
            '<div class="by">SCOTT MAYER</div></div>')

def howto():
    sample = rrow(2, glyph_on_row("ק", 2, 40, arrows=True, dots=True)
        + '<div class="anno" style="top:22pt;right:120pt">top line</div>'
        + f'<div class="anno" style="top:{GEO[2]["asc"]+GEO[2]["body"]/2-5:.0f}pt;right:120pt">dotted midline — the halfway guide</div>'
        + f'<div class="anno" style="top:{GEO[2]["asc"]+GEO[2]["body"]-5:.0f}pt;right:120pt">baseline — letters sit here</div>'
        + f'<div class="anno" style="top:{GEO[2]["asc"]+GEO[2]["body"]+12:.0f}pt;right:220pt;color:{RED}">descender room — נ ק ך ן dive here</div>')
    return f'''<div><h2>How this workbook works</h2>
<div class="box"><b>One day, ten minutes, every day.</b> Each session: warm up, learn the day's letters
(watch → trace → copy → from memory), review yesterday's, then write real words from the course.
Always right to left. Say each letter's <b>sound</b> out loud as you write it.</div>
<h3>The lines</h3>
{sample}
<p>Every practice line has the same three rules: a light <b>top line</b>, a <b>dotted midline</b>, and a strong
<b>baseline</b>. Letters fill the space from top line to baseline and sit on the baseline. In this classic hand,
four letters plunge deep below it — <span class="cur">נ ק ך ן</span> — and yes, regular nun really does dive
(verified against multiple real Israeli hands); final mem and tav dip a little. The tall letters rise well above
the top line: <span class="cur">א ל ף ץ</span>, with <span class="cur">צ ג ט</span> more modest. The finals
<span class="cur">ף ץ</span> are the surprise: in cursive they arc <i>upward</i> with no tail — the opposite of print.</p>
<h3>The dotted midline</h3>
<p>It's a practical halfway guide, not a rule every stroke must touch. Yod hangs from the top line down to about
the midline, and pe's inner curl ends near it; he's little left leg and kuf's second stroke sit a touch lower.
Use it to judge proportion — not as a precision target.</p>
<h3>The stroke diagrams</h3>
<p>Every new letter's path is traced from this book's own letterforms: the <b style="color:{GREEN}">green dot</b>
is where your pen lands — follow the arrows. Two-stroke letters (alef, he, tzadi, kuf) add a
<b style="color:{RED}">red dot</b> for stroke two. Hebrew has no rigid stroke order; these follow standard Israeli
classroom habit — top to bottom, right to left.</p>
<h3>Three rules</h3>
<p><b>1.</b> Legible and quick beats beautiful and slow. <b>2.</b> Letters never touch — Hebrew cursive has no
connections. <b>3.</b> If a letter fights you, slow to half speed; never repeat a sloppy letter more than twice
without a deliberate fix.</p></div>'''

def progress_map():
    stops = []
    for k in range(18):
        n = k+1; big = n in (6,12,18)
        lab = {6:"CHECKPOINT",12:"ALL 27",18:"FINISH"}.get(n,"")
        stops.append(f'<td class="stopc"><div class="stop {"big" if big else ""}">{n}</div><div class="stopl">{lab}</div></td>')
    bands = []
    for w in range(3):
        bands.append(f'<div class="mapband"><div class="mapwk">WEEK {w+1}</div>'
                     f'<table class="maprow"><tr>{"".join(stops[w*6:(w+1)*6])}</tr></table></div>')
    return ('<h2>Your 18 days</h2><p class="note">Fill each circle as you finish the day. The big ones are the milestones.</p>'
            + "".join(bands)
            + '<div class="box" style="margin-top:12pt"><b>The deal:</b> eighteen short sessions, no skipped days '
              '(Shabbat off, like the course). Miss one? Do yesterday\'s review line twice tomorrow — never double up on new letters.</div>')

def wall_chart():
    cells = []
    for ch in ALL:
        name, sound = NAMES[ch]
        cells.append(f'<td class="wc"><div class="wcd">{diagram_box(ch, 30)}</div>'
                     f'<div class="wcn">{name}</div><div class="wcs">{sound}</div><div class="wcp prn">{ch}</div></td>')
    rows = []
    for k in range(0, 27, 5):
        row = cells[k:k+5]
        if len(row) < 5:
            row.append(f'<td class="wc wcleg" colspan="3"><b style="color:{GREEN}">green dot</b> = pen down, follow the arrows'
                       f'<br/><b style="color:{RED}">red dot</b> = second stroke (א ה צ ק)</td>')
        rows.append("<tr>" + "".join(row) + "</tr>")
    return ('<h2>The alphabet — wall chart</h2><p class="note">All 27 forms with their writing paths. Photograph this page.</p>'
            f'<table class="wchart" dir="rtl">{"".join(rows)}</table>')

def blank_pages(n=4):
    out = []
    for k in range(n):
        rows = "".join(rrow(2) + '<div style="height:6pt"></div>' for _ in range(6))
        out.append(f'<h3 class="ph">Practice paper</h3>{rows}')
    return PB.join(out)

def certificate():
    return ('<div class="cert"><div class="certin">'
            '<div class="kicker">THE 80/20 HEBREW METHOD</div>'
            '<div class="certt">Certificate of Completion</div>'
            '<div class="certb">This certifies that</div><div class="certname"></div>'
            '<div class="certb">completed all eighteen sessions of the Cursive Handwriting Workbook<br/>'
            'and now writes Hebrew the way Israelis do — <span class="cur" style="color:#dbe8f6">בכתב יד</span>.</div>'
            '<table class="certsig"><tr><td><div class="sig"></div><div class="sigc">Date</div></td>'
            '<td><div class="sig"></div><div class="sigc">Scott Mayer · The 80/20 Hebrew Method</div></td></tr></table>'
            '</div></div>')

html = ['<html><head><meta charset="utf-8"></head><body>']
html.append(cover())
html.append(howto())
html.append(PB + progress_map())
for d in DAYS:
    html.append(PB + day_pages(d))
html.append(PB + wall_chart())
html.append(PB + blank_pages(4))
html.append(certificate())
html.append('</body></html>')

out = sys.argv[1] if len(sys.argv) > 1 else "workbook2.pdf"
weasyprint.HTML(string="".join(html)).write_pdf(out, stylesheets=[weasyprint.CSS(filename="wb2.css")])
print("built", out)
