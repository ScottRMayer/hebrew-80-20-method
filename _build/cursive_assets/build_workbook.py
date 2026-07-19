# The 80/20 Hebrew Method — Cursive Handwriting Workbook (18 days)
# Premium daily workbook: three-line ruling, stroke-arrow diagrams, expert-panel curriculum.
import weasyprint, sys, json, base64, math

S = json.load(open("strokes.json"))
ALL = list("אבגדהוזחטיכךלמםנןסעפףצץקרשת")
IDX = {ch: i for i, ch in enumerate(ALL)}
PAD_PX = 46
BODY = S["ח"]["base"] - PAD_PX          # letter-body px (top line to baseline)
NAVY, BLUE, LB, LB2, GRAY = "#16324f", "#3a6ea5", "#dbe8f6", "#eef3fa", "#8a97a6"
GREEN, RED = "#2e7d4f", "#a63a4f"
TRACE_COL = "#b9c6d8"

NAMES = {"א":("alef","' (silent catch)"),"ב":("bet / vet","b / v"),"ג":("gimel","g"),
"ד":("dalet","d"),"ה":("he","h"),"ו":("vav","v · o · u"),"ז":("zayin","z"),
"ח":("khet","kh (loch)"),"ט":("tet","t"),"י":("yod","y · i · e"),"כ":("kaf / khaf","k / kh"),
"ך":("khaf sofit","kh — final"),"ל":("lamed","l"),"מ":("mem","m"),"ם":("mem sofit","m — final"),
"נ":("nun","n"),"ן":("nun sofit","n — final"),"ס":("samekh","s"),"ע":("ayin","' (catch)"),
"פ":("pe / fe","p / f"),"ף":("fe sofit","f — final"),"צ":("tzadi","tz"),"ץ":("tzadi sofit","tz — final"),
"ק":("kuf","k"),"ר":("resh","r"),"ש":("shin / sin","sh / s"),"ת":("tav","t")}

def png64(ch):
    return base64.b64encode(open(f"glyph_{IDX[ch]:02d}.png","rb").read()).decode()

def arrowheads(pts, n):
    cum = [0.0]
    for a, b in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.hypot(b[0]-a[0], b[1]-a[1]))
    total = cum[-1]
    if total < 1: return ""
    fracs = [0.55] if n == 1 else [0.42, 0.9]
    out = []
    for f in fracs:
        d = f * total
        i = max(1, next((k for k, c in enumerate(cum) if c >= d), len(cum)-1))
        a, b = pts[i-1], pts[i]
        seg = math.hypot(b[0]-a[0], b[1]-a[1]) or 1
        t = (d - cum[i-1]) / seg
        px, py = a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])
        ux, uy = (b[0]-a[0])/seg, (b[1]-a[1])/seg
        s = 30
        tip = (px+ux*s*0.7, py+uy*s*0.7)
        l = (px-ux*s*0.45-uy*s*0.42, py-uy*s*0.45+ux*s*0.42)
        r = (px-ux*s*0.45+uy*s*0.42, py-uy*s*0.45-ux*s*0.42)
        out.append(f'<polygon points="{tip[0]:.0f},{tip[1]:.0f} {l[0]:.0f},{l[1]:.0f} {r[0]:.0f},{r[1]:.0f}"/>')
    return "".join(out)

def glyph_svg(ch, arrows=True, dots=True):
    d = S[ch]
    parts = []
    dot_r = max(10, min(17, int(0.045 * max(d["w"], d["h"]))))
    for si, s in enumerate(d["strokes"]):
        col = [NAVY, BLUE][min(si, 1)]
        pl = " ".join(f"{p[0]:.0f},{p[1]:.0f}" for p in s)
        parts.append(f'<g fill="{col}"><polyline points="{pl}" fill="none" stroke="{col}" '
                     f'stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
        if arrows:
            parts.append(arrowheads(s, 1 if len(s) < 14 else 2))
        if dots:
            parts.append(f'<circle cx="{s[0][0]:.0f}" cy="{s[0][1]:.0f}" r="{dot_r}" fill="{[GREEN,RED][min(si,1)]}"/>')
        parts.append("</g>")
    return f'<svg viewBox="0 0 {d["w"]} {d["h"]}" preserveAspectRatio="none">{"".join(parts)}</svg>'

def diagram_box(ch, box_h=50, arrows=True):
    """Free-standing diagram (underlay + arrows), aspect-true, for headers/charts."""
    d = S[ch]
    sc = min(64.0/d["w"], box_h/float(d["h"]))
    w, h = d["w"]*sc, d["h"]*sc
    return (f'<div class="diag" style="width:{w:.0f}pt;height:{h:.0f}pt">'
            f'<img src="data:image/png;base64,{png64(ch)}"/>{glyph_svg(ch, arrows)}</div>')

def on_line(ch, span, right_pt, arrows=True, dots=True, tint=True):
    """Diagram glyph positioned to sit on a ruled row's baseline, right edge at right_pt."""
    d = S[ch]
    sc = span / float(BODY)
    w, h = d["w"]*sc, d["h"]*sc
    top = span - d["base"]*sc
    img = f'<img src="data:image/png;base64,{png64(ch)}"/>' if tint else ""
    return (f'<div class="olg" style="width:{w:.0f}pt;height:{h:.0f}pt;top:{top:.1f}pt;right:{right_pt:.0f}pt">'
            f'{img}{glyph_svg(ch, arrows, dots)}</div>')

def font_pt(span): return span * 420.0 / BODY
BSHIFT = 0.21  # empirical: line-height:0 baseline offset ratio (x font-size)
def bl(span, fs): return span - BSHIFT * fs
CONTENT_W = 525  # pt, page content width
from fontTools.ttLib import TTFont as _TTF
import os as _os
_f = _TTF(_os.path.expanduser("~/.fonts/KtavYadCLM-Bold.ttf"))
_cmap, _hmtx, _upm = _f.getBestCmap(), _f["hmtx"], _f["head"].unitsPerEm
ADV = {ch: _hmtx[_cmap[ord(ch)]][0] / float(_upm) for ch in ALL if ord(ch) in _cmap}
def est_pt(text, fs, spacing_em):
    tot = 0.0
    for c in text:
        if c in ADV: tot += ADV[c] + spacing_em
        elif c == " ": tot += 0.35
        else: tot += 0.55
    return tot * fs
def fit_repeats(unit, fs, spacing_em, avail):
    per = est_pt(unit, fs, spacing_em)
    return max(1, int(avail // per))
def desc_over(text, span):
    """pt that the deepest char dips below the baseline"""
    d = 0
    for c in text:
        if c in S:
            d = max(d, ((S[c]["h"] - PAD_PX) - S[c]["base"]) * span / float(S["ח"]["base"] - PAD_PX))
    return max(0.0, d)

def asc_over(text, span):
    """pt that the tallest char rises above the row top line"""
    over = 0
    for c in text:
        if c in S:
            over = max(over, (S[c]["base"] - PAD_PX - BODY) * span / float(BODY))
    return max(0.0, over)

def rrow(span, desc, inner="", cls="", mt=0):
    """Three-line ruled row: solid top, dashed mid, solid baseline; descender space below."""
    style = f"height:{span+desc}pt" + (f";margin-top:{mt:.0f}pt" if mt else "")
    return (f'<div class="rrow {cls}" style="{style}">'
            f'<div class="rl rtop"></div>'
            f'<div class="rl rmid" style="top:{span*0.5:.1f}pt"></div>'
            f'<div class="rl rbase" style="top:{span}pt"></div>{inner}</div>')

def trace_row(span, desc, text, n_dark=1, spacing="0.5em", extra="", right=24):
    fs = font_pt(span)
    sp_em = float(spacing.replace("em",""))
    letters = list(text)
    while len(letters) > 2 and est_pt("".join(letters), fs, sp_em) > CONTENT_W - right - 14:
        letters.pop()
    spans = []
    for i, ch in enumerate(letters):
        col = "#43536a" if i < n_dark else TRACE_COL
        spans.append(f'<span style="color:{col}">{ch}</span>')
    body = f'<div class="rtext" style="top:{bl(span,fs):.1f}pt;font-size:{fs:.0f}pt;letter-spacing:{spacing};right:{right}pt">{"".join(spans)}</div>'
    return rrow(span, max(desc, desc_over(text, span) + 5), body + extra, mt=asc_over(text, span) + 4)

def copy_row(span, desc, ch, models=2, key=True):
    fs = font_pt(span)
    body = (f'<div class="rtext" style="top:{bl(span,fs):.1f}pt;font-size:{fs:.0f}pt;letter-spacing:0.5em">'
            + f'<span style="color:{TRACE_COL}">{ch}</span>' * models + '</div>')
    k = f'<div class="rkey">{ch}</div>' if key else ""
    return rrow(span, max(desc, desc_over(ch, span) + 5), body + k, mt=asc_over(ch, span) + 4)

def word_row(span, desc, he, reps=2):
    fs = font_pt(span) * 0.96
    while reps > 1 and est_pt(he, fs, 0.08) * reps + 30*(reps-1) > CONTENT_W - 50:
        reps -= 1
    m = ('<span style="color:%s">%s</span>' % (TRACE_COL, he)) 
    gap = '<span style="letter-spacing:0">&nbsp;&nbsp;&nbsp;&nbsp;</span>'
    body = (f'<div class="rtext" style="top:{bl(span,fs):.1f}pt;font-size:{fs:.0f}pt;letter-spacing:0.08em">'
            + gap.join([m]*reps) + '</div>')
    return rrow(span, max(desc, desc_over(he, span) + 5), body, mt=asc_over(he, span) + 4)

def empty_rows(span, desc, n):
    return "".join(rrow(span, desc) for _ in range(n))

# ---------------- curriculum data (expert panel, mapped to course vocab) ----------------
# words: (hebrew, translit, english)  — only letters already taught by that day
DAYS = [
 dict(n=1, letters=["י","ו","ן"], title="Three lengths of one stroke",
      words=[], review=[],
      tip="All three are the same downstroke — only the length changes. Yod hangs high, vav sits on the baseline, final nun dives below it.",
      warm=None),
 dict(n=2, letters=["ר","ד","כ","ך"], title="The curve family",
      words=[("כן","ken","yes"),("יד","yad","hand"),("דוד","dod","uncle"),("דרך","DErekh","way / road")],
      review=["י","ו","ן"],
      tip="Resh and dalet both start with a top bar — dalet's corner is sharper. Khaf is one smooth c-curve; its final form ך takes the same start and plunges straight down.",
      warm="ו"),
 dict(n=3, letters=["נ","ג","ז"], title="Hooks and tails",
      words=[("גן","gan","garden"),("דג","dag","fish"),("גזר","GEzer","carrot"),("נר","ner","candle")],
      review=["ר","ד","כ","ך"],
      tip="Nun's tail dives below the line — that dip is real cursive, seen in every Israeli hand. Final nun ן from Day 1 plunges even deeper and straighter.",
      warm="כ"),
 dict(n=4, letters=["ח","ת"], title="The twins: khet and tav",
      words=[("חג","khag","holiday"),("תור","tor","turn / queue"),("יחד","YAkhad","together"),("חדר","KHEder","room")],
      review=["נ","ג","ז"],
      tip="Master khet fully before touching tav. Then write tav as “khet plus a foot” — the little bottom-left flick dips just below the line, and it's the only difference readers can see.",
      warm="נ"),
 dict(n=5, letters=["ב","ל"], title="Flat base, high flyer",
      words=[("לב","lev","heart"),("כלב","KElev","dog"),("בית","BAyit","house / home"),("גדול","gadol","big")],
      review=["ח","ת"],
      tip="Bet ends on a flat base — that base is what separates it from khaf. Lamed climbs far above the top line, and it's the only letter written bottom-to-top.",
      warm="ח"),
 dict(n=6, letters=[], title="Week 1 checkpoint", checkpoint=1,
      words=[("כן","ken","yes"),("יד","yad","hand"),("בית","BAyit","house"),("גדול","gadol","big")],
      review=["י","ו","ן","ר","ד","כ","ך","נ","ג","ז","ח","ת","ב","ל"], tip=None, warm=None),
 dict(n=7, letters=["ה","ק"], title="Two-stroke letters",
      words=[("זה","ze","this"),("תודה","toda","thanks"),("חבר","khaver","friend"),("ילדה","yalda","girl")],
      review=["ב","ל"],
      tip="He is two parts: the big shape first, then the small left leg — leave the gap. Kuf too: bowl first, then the descender that drops below the line.",
      warm="ר"),
 dict(n=8, letters=["ס","ט"], title="Round forms",
      words=[("טוב","tov","good"),("בסדר","beSEder","okay / fine"),("סליחה","slikha","sorry"),("קטן","katan","small")],
      review=["ה","ק"],
      tip="Samekh is a closed circle drawn clockwise from the top. Tet stays open and its tail climbs above the top line — if you close it and flatten it, it becomes samekh.",
      warm="כ"),
 dict(n=9, letters=["מ","ם"], title="Mem and its final",
      words=[("מה","ma","what"),("מי","mi","who"),("מים","MAyim","water"),("מקום","makom","place")],
      review=["ס","ט"],
      tip="Regular mem is a zigzag like a mirrored N. Final mem ם closes into a shape with a flat top corner — round it fully and it reads as samekh.",
      warm="ס"),
 dict(n=10, letters=["פ","צ","ף","ץ"], title="Spirals and threes",
      words=[("פה","po","here"),("יפה","yafe","pretty / nice"),("צריך","tzarikh","need"),("קפה","kafe","coffee")],
      review=["מ","ם"],
      tip="Pe spirals inward — outer loop first, small curl last. Tzadi is a 3 plus a sweeping second-stroke tail. Both finals ף ץ sweep up ABOVE the top line — no downward tail, the opposite of their print forms.",
      warm="ט",
      extra=[("סוף","sof","end"),("כסף","KEsef","money"),("מיץ","mitz","juice")]),
 dict(n=11, letters=["ש","ע"], title="Shin and ayin",
      words=[("שלום","shalom","hello / peace"),("שם","shem","name"),("יש","yesh","there is"),("עברית","ivrit","Hebrew")],
      review=["פ","צ","ף","ץ"],
      tip="Shin is one flowing e-shape — no lifting. Today you can finally write שלום.",
      warm="פ"),
 dict(n=12, letters=["א"], title="Alef — the capstone", checkpoint=2,
      words=[("אני","ani","I"),("לא","lo","no"),("אמא","Ima","mom"),("אבא","Aba","dad")],
      review=["ש","ע"],
      tip="Alef is two strokes: the arc first (top to bottom), then the tall slanted line — in this hand they cross, and the slash rises above the top line.",
      warm="ע"),
 dict(n=13, letters=[], title="Building longer words", app=True,
      words=[("בבקשה","bevakasha","please"),("משפחה","mishpakha","family"),("איפה","EIfo","where"),("עבודה","avoda","work / job")],
      review=[], tip="Say each word aloud syllable by syllable as you write it. Letter sizes should stay even from first letter to last.", warm="א"),
 dict(n=14, letters=[], title="Spacing and rhythm", app=True,
      words=[("תודה רבה","toda raba","thanks a lot"),("מה נשמע","ma nishma","how's it going?"),("בוקר טוב","BOker tov","good morning"),("כל יום","kol yom","every day")],
      review=[], tip="Letters in a word sit close but never touch — Hebrew cursive has no connections. Leave a full finger-width between words.", warm="ש"),
 dict(n=15, letters=[], title="Phrases from the course", app=True,
      words=[("קוראים לי","kor'im li","my name is…"),("נעים מאוד","na'im me'od","nice to meet you"),("אני לומד עברית","ani lomed ivrit","I'm learning Hebrew"),("יש לי חבר","yesh li khaver","I have a friend")],
      review=[], tip="Write the phrase once slowly, once at natural speed. The second one is the real test.", warm="ק"),
 dict(n=16, letters=[], title="Speed day", app=True,
      words=[("שלום","shalom","hello"),("תודה","toda","thanks"),("בסדר","beSEder","okay"),("אני","ani","I"),("מה","ma","what")],
      review=[], tip="Set a timer: 60 seconds per line, as many legible repeats as you can. Legible beats pretty — speed exposes which letters wobble.", warm="ו"),
 dict(n=17, letters=[], title="Legibility clinic", app=True, clinic=True,
      words=[],
      review=[], tip="Today is surgery on your five weakest letters from the Day 12 checkpoint. Alternate look-alike pairs until a stranger could tell them apart.", warm="י"),
 dict(n=18, letters=[], title="Final: write like an Israeli", final=True,
      words=[], review=[], tip=None, warm=None),
]

WEEK_SPAN = {1: (40, 20), 2: (32, 16), 3: (26, 13)}
def week_of(n): return 1 if n <= 6 else (2 if n <= 12 else 3)

def label(txt): return f'<div class="slab">{txt}</div>'

def tip_strip(txt):
    return f'<div class="tip"><span class="tk">TIP</span>{txt}</div>' if txt else ""

def day_header(d):
    week = week_of(d["n"])
    chips = "".join(
        f'<div class="chip"><div class="chip-cur">{ch}</div><div class="chip-prn">{ch}</div></div>'
        for ch in d["letters"])
    dots = "".join(f'<span class="pd {"pf" if k < d["n"] else ""}"></span>' for k in range(18))
    return (f'<table class="dhead"><tr>'
            f'<td class="dbadge-c"><div class="dbadge"><div class="dl">DAY</div><div class="dn">{d["n"]:02d}</div></div></td>'
            f'<td class="dtitle-c"><div class="dwk">WEEK {week} · {d["title"].upper()}</div>'
            f'<div class="dchips" dir="rtl">{chips}</div></td>'
            f'<td class="ddate-c"><div class="ddate">Date ______________</div><div class="pdots">{dots}</div></td>'
            f'</tr></table>')

def win_line(d):
    return ('<div class="win"><span class="wk-box">☐ trace</span><span class="wk-box">☐ copy</span>'
            '<span class="wk-box">☐ from memory</span><span class="wlab">Today\'s win:</span>'
            '<span class="wline"></span></div>')

def letter_teach(ch, span, desc, compact=False):
    """Watch → trace → copy → memory block for one new letter."""
    name, sound = NAMES[ch]
    two = len(S[ch]["strokes"]) > 1
    stroke_note = "two strokes — green dot first, then red" if two else "one stroke — start at the green dot"
    intro = (f'<table class="lintro"><tr>'
             f'<td class="li-d">{diagram_box(ch, 46)}</td>'
             f'<td class="li-t"><b>{name}</b> · sound: {sound}<br/><span class="li-n">{stroke_note}</span></td>'
             f'<td class="li-p"><span class="prn">{ch}</span><div class="li-pl">PRINT</div></td></tr></table>')
    watch_models = "".join(on_line(ch, span, 24 + k*(span*1.1), arrows=(k == 0), dots=True) for k in range(2))
    fs = font_pt(span)
    n_tr = min(5, fit_repeats(ch, fs, 0.5, CONTENT_W - (24 + 2.35*span) - 14))
    tr = (f'<div class="rtext" style="top:{bl(span,fs):.1f}pt;font-size:{fs:.0f}pt;letter-spacing:0.5em;'
          f'right:{24 + 2.35*span:.0f}pt;color:{TRACE_COL}">' + ch*n_tr + '</div>')
    out = [intro,
           label("WATCH &amp; TRACE — start at the dot, follow the arrows, then keep going"),
           rrow(span, max(desc, desc_over(ch, span) + 5), watch_models + tr, mt=asc_over(ch, span) + 5),
           label("COPY — two models, then on your own"),
           copy_row(span, desc, ch, models=2),
           label("FROM MEMORY — no peeking"),
           copy_row(span, desc, ch, models=0, key=True)]
    return f'<div class="teach">{"".join(out)}</div>'

def review_block(letters, span, desc):
    if not letters: return ""
    seq = "".join(letters[:8])
    return (label("REVIEW — yesterday + one old friend")
            + trace_row(span, desc, seq, n_dark=0, spacing="0.9em"))

def words_block(words, span, desc, reps=2, heading="WRITE WORDS"):
    if not words: return ""
    out = [label(heading)]
    for he, tl, en in words:
        out.append(f'<div class="wcap"><span class="prn">{he}</span> <b class="tl">{tl}</b> — {en}</div>')
        out.append(word_row(span, desc, he, reps))
    return "".join(out)

def warm_block(ch, span, desc):
    if not ch: return ""
    fs = font_pt(span)
    n = min(10, fit_repeats(ch, fs, 0.35, CONTENT_W - 44))
    return (label("WARM-UP — loose wrist, half pressure")
            + trace_row(span, desc, ch*n, n_dark=0, spacing="0.35em"))

def day_pages(d):
    span, desc = WEEK_SPAN[week_of(d["n"])]
    out = ['<div class="pagebreak"></div>', day_header(d)]
    if d.get("checkpoint"):
        out.append(checkpoint_body(d, span, desc))
        return "".join(out)
    if d.get("final"):
        out.append(final_body(span, desc)); return "".join(out)
    if d.get("clinic"):
        body = clinic_body(span, desc)
        out.append(body[:body.rindex('<div class="rrow')] + '<div class="keep">'
                   + body[body.rindex('<div class="rrow'):] + win_line(d) + '</div>')
        return "".join(out)
    out.append(warm_block(d.get("warm"), span, desc))
    for ch in d["letters"]:
        out.append(letter_teach(ch, span, desc, compact=(ch in "ךםףץ")))
    out.append(review_block(d.get("review", []), span, desc))
    if d.get("app"):
        out.append(words_block(d["words"], span, desc, reps=2, heading="WRITE — model at the right, continue leftward"))
        out.append(empty_rows(span, desc, 2))
    else:
        out.append(words_block(d["words"], span, desc, reps=2))
    if d.get("extra"):
        out.append(words_block(d["extra"], span, desc, reps=2,
                   heading="FINALS DRILL — final forms live only at the end of a word"))
        out.append(empty_rows(span, desc, 1))
    tail = '<div class="tail">' + tip_strip(d.get("tip")) + win_line(d) + '</div>'
    last = out.pop() if out else ""
    out.append('<div class="keep">' + last + tail + '</div>')
    return "".join(out)

def rate_row(ch):
    return (f'<td class="ck-l"><span class="cur ck-g">{ch}</span>'
            f'<div class="ck-r"><span>easy</span><span class="ckc"></span><span>ok</span><span class="ckc"></span>'
            f'<span>hard</span><span class="ckc"></span></div></td>')

def checkpoint_body(d, span, desc):
    letters = d["review"] if d["n"] == 6 else ALL
    rows, cells = [], []
    for ch in letters:
        cells.append(rate_row(ch))
        if len(cells) == 7:
            rows.append("<tr>" + "".join(cells) + "</tr>"); cells = []
    if cells: rows.append("<tr>" + "".join(cells) + "</tr>")
    grid = f'<table class="ckgrid">{"".join(rows)}</table>'
    extra = ""
    if d["n"] == 12:
        extra = letter_teach("א", span, desc) + words_block(d["words"], span, desc)
    else:
        extra = words_block(d["words"], span, desc, heading="FROM MEMORY — write each word without looking back")
    return (extra
            + label("RATE EVERY LETTER — circle one")
            + grid
            + label("COPY A LINE, THEN CIRCLE YOUR THREE WEAKEST LETTERS")
            + '<div class="keep">' + empty_rows(span, desc, 1)
            + '<div class="wcap">Confidence today: <span class="c5">① ② ③ ④ ⑤</span> · Still fuzzy: '
              '<span class="wline" style="width:180pt"></span></div>' + win_line(None) + '</div>')

def clinic_body(span, desc):
    pairs = [("ח","ת"), ("ס","ם"), ("כ","ב"), ("י","ן")]
    out = [label("MY FIVE WEAKEST (copy from Day 12): "
                 + "&nbsp;".join("____" for _ in range(5)))]
    out.append(empty_rows(span, desc, 2))
    out.append(label("CONTRAST DRILL — alternate the pair, keep the difference obvious"))
    for a, b in pairs:
        out.append(trace_row(span, desc, (a+b)*4, n_dark=2, spacing="0.7em"))
    out.append(label("FREE LINE — your hardest letter, a full row, best-of circled"))
    out.append(empty_rows(span, desc, 1))
    return "".join(out)

def final_body(span, desc):
    passage = ["שלום! קוראים לי ____.", "אני גר בעיר.", "אני לומד עברית.", "יש לי חבר טוב. תודה!"]
    translit = "shalom! kor'im li ____. ani gar ba-ir. ani lomed ivrit. yesh li khaver tov. toda!"
    out = [label("THE PASSAGE — read it, then copy it below, one sentence per pair of lines")]
    out.append(f'<div class="passage" dir="rtl">{"<br/>".join(passage)}</div>')
    out.append(f'<div class="wcap" style="margin-top:2pt"><i>{translit}</i> — “Hello! My name is ____. I live in the city. I\'m learning Hebrew. I have a good friend. Thanks!”</div>')
    for _ in passage:
        out.append(empty_rows(span, desc, 2))
    out.append(label("SCORE YOURSELF — 1–5 each: letter shapes · sizing · spacing · right-to-left flow"))
    out.append('<div class="wcap">Shapes ①②③④⑤ &nbsp; Sizing ①②③④⑤ &nbsp; Spacing ①②③④⑤ &nbsp; Flow ①②③④⑤ &nbsp; → Now flip back to Day 1 and enjoy the difference.</div>')
    return "".join(out)

def cover():
    strip = "אבגדהוזחטיכךלמםנןסעפףצץקרשת"
    return (f'<div class="cover"><div class="kicker">THE 80/20 HEBREW METHOD · COMPANION WORKBOOK</div>'
            f'<h1>Cursive Handwriting<br/>Workbook</h1>'
            f'<div class="he-big" dir="rtl">כתב יד</div>'
            f'<div class="sub">Learn ktav yad — the Hebrew Israelis actually write —<br/>'
            f'in 18 guided sessions. Ten minutes a day, stroke by stroke.</div>'
            f'<div class="strip" dir="rtl">{strip}</div>'
            f'<div class="by">SCOTT MAYER</div></div>')

def howto():
    span, desc = 40, 14
    sample = rrow(span, desc, on_line("ק", span, 30) +
        f'<div class="anno" style="top:-9pt;right:110pt">top line</div>'
        f'<div class="anno" style="top:{span*0.5-9:.0f}pt;right:110pt">midline — proportion guide</div>'
        f'<div class="anno" style="top:{span-9}pt;right:110pt">baseline — letters sit here</div>'
        f'<div class="anno" style="top:{span+3}pt;right:200pt;color:#a63a4f">descenders drop below (נ ק ך ן)</div>')
    return f'''<div>
<h2>How this workbook works</h2>
<div class="box"><b>One day, ten minutes, every day.</b> Each session: warm up, learn one to four letterforms
(watch → trace → copy → from memory), review yesterday's, then write real words from the course.
Always right to left. Say each letter's <b>sound</b> out loud as you write it.</div>
<h3>The lines</h3>
{sample}
<p>Letters fill the space from the <b>top line</b> to the <b>baseline</b>. In this classic hand, four letters plunge
deep below the baseline: <span class="cur" style="font-size:13pt">נ ק ך ן</span> — yes, regular nun dives under the
line (verified against multiple real Israeli hands); final mem and tav dip a little too. The tall letters rise well
<b>above</b> the top line: <span class="cur" style="font-size:13pt">א ל ף ץ</span>, with
<span class="cur" style="font-size:13pt">צ ג ט</span> rising more modestly — and the finals
<span class="cur" style="font-size:13pt">ף ץ</span> are the surprise: in cursive they arc <i>upward</i> with no
downward tail, the opposite of their block-print look. Rows shrink each week: big in Week 1, near-natural by Week 3.</p>
<p><b>The dashed middle line</b> is a practical halfway guide, not a rule every stroke must touch. Yod hangs from the
top line down to about the midline, and pe's inner curl ends near it; he's little left leg and kuf's second stroke sit
a touch lower, about a third of the way up. Use it to judge proportion — not as a precision target.</p>
<h3>The stroke diagrams</h3>
<p>Every new letter comes with a traced path from this book's own letterforms: the
<b style="color:{GREEN}">green dot</b> is where your pen lands — follow the arrows. Two-stroke letters
(alef, he, kuf) add a <b style="color:{RED}">red dot</b> for stroke two. Hebrew has no rigid stroke order;
these follow standard Israeli classroom habit — top to bottom, right to left.</p>
<h3>Three rules</h3>
<p><b>1.</b> Legible and quick beats beautiful and slow. <b>2.</b> Letters never touch — Hebrew cursive has no
connections. <b>3.</b> If a letter fights you, slow down to half speed; never repeat a sloppy letter more than
twice without a deliberate fix.</p>
</div>'''

def progress_map():
    stops = []
    for k in range(18):
        n = k + 1
        big = n in (6, 12, 18)
        cls = "stop big" if big else "stop"
        lab_txt = {6: "CHECKPOINT", 12: "ALL 27 LETTERS", 18: "FINISH"}.get(n, "")
        stops.append(f'<td class="stop-c"><div class="{cls}">{n}</div><div class="stop-l">{lab_txt}</div></td>')
    rows = []
    for w in range(3):
        seg = "".join(stops[w*6:(w+1)*6])
        rows.append(f'<div class="mapband"><div class="mapwk">WEEK {w+1}</div>'
                    f'<table class="maprow"><tr>{seg}</tr></table></div>')
    return ('<div class="pagebreak"></div><h2>Your 18 days</h2>'
            '<p class="note">Fill in each circle as you finish the day. Three circles a week bigger than the rest — those are the ones that matter.</p>'
            + "".join(rows)
            + '<div class="box" style="margin-top:14pt"><b>The deal you\'re making:</b> eighteen short sessions, no skipped days'
              ' (Shabbat off, like the course). Miss a day? Do yesterday\'s review line twice tomorrow — don\'t double up on new letters.</div>')

def wall_chart():
    cells = []
    for ch in ALL:
        name, sound = NAMES[ch]
        cells.append(f'<td class="wc-c"><div class="wc-d">{diagram_box(ch, 34)}</div>'
                     f'<div class="wc-n">{name}</div><div class="wc-s">{sound}</div>'
                     f'<div class="wc-p prn">{ch}</div></td>')
    rows = []
    for k in range(0, 27, 5):
        row = cells[k:k+5]
        if len(row) < 5:
            row.append('<td class="wc-c wc-leg" colspan="3"><b>green dot</b> = pen down, follow the arrows'
                       '<br/><b style="color:#a63a4f">red dot</b> = second stroke (א ג ה צ ק)</td>')
        rows.append("<tr>" + "".join(row) + "</tr>")
    return ('<div class="pagebreak"></div><h2>The alphabet — wall chart</h2>'
            '<p class="note">All 27 forms with their writing paths. Photograph this page or tear it out.</p>'
            f'<table class="wchart" dir="rtl">{"".join(rows)}</table>')

def blank_pages(n=4):
    out = []
    for k in range(n):
        out.append('<div class="pagebreak"></div><h2 style="font-size:13pt">Practice paper</h2>')
        for _ in range(9):
            out.append(rrow(36, 16, cls="mb8"))
    return "".join(out)

def certificate():
    return ('<div class="cert"><div class="cert-in">'
            '<div class="kicker">THE 80/20 HEBREW METHOD</div>'
            '<div class="cert-t">Certificate of Completion</div>'
            '<div class="cert-b">This certifies that</div>'
            '<div class="cert-name"></div>'
            '<div class="cert-b">completed all eighteen sessions of the Cursive Handwriting Workbook<br/>'
            'and now writes Hebrew the way Israelis do — <span class="cur" style="font-size:15pt">בכתב יד</span>.</div>'
            '<table class="cert-sig"><tr><td><div class="sigline"></div><div class="sigcap">Date</div></td>'
            '<td><div class="sigline"></div><div class="sigcap">Scott Mayer · The 80/20 Hebrew Method</div></td></tr></table>'
            '</div></div>')

CSS = open("workbook.css").read()

html = ['<html><head><meta charset="utf-8"></head><body>']
html.append(cover())
html.append(howto())
html.append(progress_map())
for d in DAYS:
    html.append(day_pages(d))
html.append(wall_chart())
html.append(blank_pages(4))
html.append(certificate())
html.append('</body></html>')

out = sys.argv[1] if len(sys.argv) > 1 else "workbook.pdf"
weasyprint.HTML(string="".join(html)).write_pdf(out, stylesheets=[weasyprint.CSS(string=CSS)])
print("built", out)
