# Builds "The 80/20 Hebrew Method — Cursive Practice Packet.pdf"
# Fonts: Playpen Sans Hebrew (cursive models), Noto Sans Hebrew (print ref), Rubik (UI)
# Stroke diagrams: strokes.json + glyph_XX.png from extract_strokes.py
import weasyprint, sys, json, base64, math

STROKES = json.load(open("strokes.json"))

def _arrowheads(pts, n):
    """Triangles along polyline at spaced fractions, oriented to the tangent."""
    segs, cum = [], [0.0]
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
        l = (px-ux*s*0.45 - uy*s*0.42, py-uy*s*0.45 + ux*s*0.42)
        r = (px-ux*s*0.45 + uy*s*0.42, py-uy*s*0.45 - ux*s*0.42)
        out.append(f'<polygon points="{tip[0]:.0f},{tip[1]:.0f} {l[0]:.0f},{l[1]:.0f} {r[0]:.0f},{r[1]:.0f}"/>')
    return "".join(out)

def diagram(ch, idx, box_h=52):
    d = STROKES[ch]
    W, H = d["w"], d["h"]
    sc = min(66.0 / W, box_h / float(H))
    box_w, box_h = W * sc, H * sc
    png64 = base64.b64encode(open(f"glyph_{idx:02d}.png", "rb").read()).decode()
    colors = ["#16324f", "#3a6ea5"]
    dots = ["#2e7d4f", "#a63a4f"]
    parts = []
    for si, s in enumerate(d["strokes"]):
        col = colors[min(si, 1)]
        pl = " ".join(f"{p[0]:.0f},{p[1]:.0f}" for p in s)
        n_arrows = 1 if len(s) < 14 else 2
        parts.append(f'<g fill="{col}"><polyline points="{pl}" fill="none" stroke="{col}" '
                     f'stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'{_arrowheads(s, n_arrows)}'
                     f'<circle cx="{s[0][0]:.0f}" cy="{s[0][1]:.0f}" r="16" fill="{dots[min(si,1)]}"/></g>')
    return (f'<div class="diag" style="width:{box_w:.0f}pt;height:{box_h:.0f}pt">'
            f'<img src="data:image/png;base64,{png64}"/>'
            f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none">{"".join(parts)}</svg></div>')

LETTERS = [
    # (glyph, name, sound, is_final, note)
    ("א", "alef",  "' — silent catch (uh-oh)", False, "two strokes: the arc, then the tall slash across it"),
    ("ב", "bet / vet", "b (with dot) / v", False, "finishes with a flat base"),
    ("ג", "gimel", "g (always hard)", False, ""),
    ("ד", "dalet", "d", False, ""),
    ("ה", "he",    "h", False, ""),
    ("ו", "vav",   "v (also the vowels o / u)", False, "a single stroke down to the line"),
    ("ז", "zayin", "z", False, ""),
    ("ח", "khet",  "kh — throaty, as in “loch”", False, "looks like an n"),
    ("ט", "tet",   "t", False, "its tail climbs above the top line"),
    ("י", "yod",   "y (also the vowels i / e)", False, "tiny — hangs high, never reaches the line"),
    ("כ", "kaf / khaf", "k (with dot) / kh", False, "a smooth c-curve"),
    ("ך", "khaf sofit", "kh — final form", True, "drops below the line"),
    ("ל", "lamed", "l", False, "climbs far above the top line — written bottom-to-top"),
    ("מ", "mem",   "m", False, ""),
    ("ם", "mem sofit", "m — final form", True, "closed ring with a small tail off the left side"),
    ("נ", "nun",   "n", False, "the tail dives below the line"),
    ("ן", "nun sofit", "n — final form", True, "long stroke plunging below the line"),
    ("ס", "samekh","s", False, "a closed round o"),
    ("ע", "ayin",  "' — like alef, a small catch", False, ""),
    ("פ", "pe / fe", "p (with dot) / f", False, ""),
    ("ף", "fe sofit", "f — final form", True, "sweeps up above the top line — no tail below, unlike print"),
    ("צ", "tzadi", "tz — as in “cats”", False, ""),
    ("ץ", "tzadi sofit", "tz — final form", True, "sweeps up above the top line — no tail below, unlike print"),
    ("ק", "kuf",   "k", False, "tail drops below the line"),
    ("ר", "resh",  "r — back of the throat", False, ""),
    ("ש", "shin / sin", "sh / s", False, "a rounded e-shape"),
    ("ת", "tav",   "t", False, "like khet, plus a foot flick dipping just below the line"),
]

WORDS = [  # verbatim from 04-CORE-VOCABULARY-400.md, weeks 1–2
    ("שלום", "shalom", "hello / peace"),
    ("כן", "ken", "yes"),
    ("לא", "lo", "no / not"),
    ("תודה", "toda", "thanks"),
    ("בבקשה", "bevakasha", "please / you're welcome"),
    ("סליחה", "slikha", "sorry / excuse me"),
    ("אני", "ani", "I"),
    ("אתה", "ata", "you (m.sg)"),
    ("מה", "ma", "what"),
    ("טוב", "tov", "good"),
    ("בסדר", "beSEder", "okay / fine"),
    ("שם", "shem", "name"),
    ("אמא", "Ima", "mom"),
    ("אבא", "Aba", "dad"),
]

CSS = """
@page { size: letter; margin: 0.55in 0.6in 0.7in 0.6in;
  @bottom-center { content: "The 80/20 Hebrew Method — Cursive Practice Packet   ·   " counter(page);
    font-family: Rubik; font-size: 8pt; letter-spacing: 0.06em; color: #8a97a6; } }
@page cover { margin: 0; background: #16324f; @bottom-center { content: none; } }
body { font-family: Rubik; color: #1c2430; font-size: 10pt; margin: 0; }
.cover { page: cover; height: 11in; padding: 1.1in 0.9in; box-sizing: border-box; }
.cover .kicker { letter-spacing: .32em; text-transform: uppercase; font-size: 10pt; color: #9fc0e8; }
.cover h1 { font-weight: 800; color: #fff; font-size: 44pt; line-height: 1.05; margin: 12mm 0 0 0; }
.cover .he-big { font-family: "Ktav Yad CLM"; font-style: italic; font-weight: 700; color: #9fc0e8; font-size: 54pt; direction: rtl; margin-top: 10mm; }
.cover .sub { font-weight: 300; font-size: 15pt; color: #dbe8f6; margin-top: 7mm; line-height: 1.5; }
.cover .strip { font-family: "Ktav Yad CLM"; font-style: italic; font-weight: 700; direction: rtl; color: #35597f; font-size: 21pt; margin-top: 16mm; line-height: 1.9; letter-spacing: 0.08em; }
.cover .by { color: #9aa7b6; font-size: 10.5pt; margin-top: 14mm; letter-spacing: 0.14em; text-transform: uppercase; }

h2 { color: #16324f; font-size: 19pt; font-weight: 700; margin: 0 0 6pt 0; }
h3 { color: #16324f; font-size: 12.5pt; font-weight: 700; margin: 14pt 0 4pt 0; }
p  { line-height: 1.45; margin: 4pt 0; }
.box { background: #eef3fa; border-left: 3pt solid #3a6ea5; padding: 8pt 11pt; margin: 8pt 0; }
.box b { color: #16324f; }
ul { margin: 4pt 0 4pt 16pt; padding: 0; } li { margin: 3pt 0; line-height: 1.4; }

table.look { border-collapse: collapse; width: 100%; margin-top: 6pt; }
table.look td, table.look th { border: 0.75pt solid #cfd6de; padding: 5pt 8pt; text-align: left; vertical-align: middle; }
table.look th { background: #16324f; color: #fff; font-size: 9pt; letter-spacing: 0.05em; }
.cur { font-family: "Ktav Yad CLM"; font-style: italic; font-weight: 700; direction: rtl; unicode-bidi: isolate; }
.prn { font-family: "Noto Sans Hebrew"; direction: rtl; unicode-bidi: isolate; }
td.cur { font-size: 20pt; text-align: center; width: 1.1in; }

.letter { page-break-inside: avoid; margin-bottom: 7pt; }
.lhead { direction: rtl; margin-bottom: 3pt; }
.lhead td { vertical-align: middle; }
.gbox { width: 52pt; height: 52pt; border: 1.4pt solid #3a6ea5; border-radius: 5pt; background: #eef3fa;
  font-family: "Ktav Yad CLM"; font-style: italic; font-weight: 700; font-size: 30pt; text-align: center; line-height: 50pt; color: #16324f; }
.diag { position: relative; display: inline-block; }
.diag img, .diag svg { position: absolute; left: 0; top: 0; width: 100%; height: 100%; }
.dcell { width: 74pt; text-align: center; height: 58pt; border: 1.2pt solid #3a6ea5; border-radius: 5pt; background: #fff; padding: 2pt 3pt; }
.linfo { padding-right: 10pt; direction: ltr; text-align: left; }
.lname { font-size: 13pt; font-weight: 700; color: #16324f; }
.lname .fin { font-weight: 400; color: #a63a4f; font-size: 9.5pt; }
.lsound { font-size: 9.5pt; color: #4a5666; margin-top: 2pt; }
.lnote { font-size: 8.5pt; color: #8a97a6; font-style: italic; margin-top: 1pt; }
.pref { direction: rtl; font-family: "Noto Sans Hebrew"; font-size: 24pt; color: #9aa7b6; width: 50pt; text-align: center; }
.preflab { font-size: 6.5pt; color: #9aa7b6; text-transform: uppercase; letter-spacing: 0.08em; text-align: center; direction: ltr; }

.row { direction: rtl; margin-bottom: 3pt; }
.cell { display: inline-block; width: 58pt; height: 46pt; margin-left: 3.5pt; position: relative;
  border: 0.6pt solid #d8dee6; border-radius: 2pt; vertical-align: top;
  background-image: linear-gradient(to bottom, transparent 0, transparent 15.5pt, #dbe8f6 15.5pt, #dbe8f6 16.25pt, transparent 16.25pt),
                    linear-gradient(to bottom, transparent 0, transparent 28pt, #b7c0cc 28pt, #b7c0cc 28.9pt, transparent 28.9pt); }
.cell span { position: absolute; top: 23.8pt; left: 0; right: 0; line-height: 0; text-align: center;
  font-family: "Ktav Yad CLM"; font-style: italic; font-weight: 700; font-size: 20pt; }
.m0 { color: #43536a; } .m1 { color: #b9c6d8; }

.wrow { page-break-inside: avoid; margin-bottom: 15pt; }
.wcap { margin-bottom: 3pt; }
.wcap .en { font-size: 10pt; color: #1c2430; }
.wcap .tl { color: #3a6ea5; font-weight: 500; }
.wcap .prn { font-size: 13pt; color: #4a5666; margin-left: 8pt; }
.wline { direction: rtl; height: 56pt; position: relative; border: 0.6pt solid #d8dee6; border-radius: 2pt;
  background-image: linear-gradient(to bottom, transparent 0, transparent 36pt, #b7c0cc 36pt, #b7c0cc 36.9pt, transparent 36.9pt); }
.wline span { position: absolute; top: 31.4pt; right: 10pt; line-height: 0;
  font-family: "Ktav Yad CLM"; font-style: italic; font-weight: 700; font-size: 22pt; color: #b9c6d8; letter-spacing: 0.1em; }
.pagebreak { page-break-before: always; }
.note { font-size: 8.5pt; color: #8a97a6; font-style: italic; }
"""

def letter_block(g, name, sound, is_final, note, idx):
    fin = ' <span class="fin">▪ final form (end of word only)</span>' if is_final else ""
    note_html = f'<div class="lnote">{note}</div>' if note else ""
    rows = []
    # row 1: full trace; row 2: alternating; row 3: empty
    for r, pattern in enumerate([[1]*8, [1,0,1,0,1,0,1,0], [0]*8]):
        cells = []
        for i, filled in enumerate(pattern):
            cls = "m0" if (r == 0 and i == 0) else "m1"
            inner = f'<span class="{cls}">{g}</span>' if filled else ""
            cells.append(f'<div class="cell">{inner}</div>')
        rows.append(f'<div class="row">{"".join(cells)}</div>')
    return f'''<div class="letter">
<table class="lhead" style="width:100%"><tr>
<td class="dcell">{diagram(g, idx)}</td>
<td class="linfo"><div class="lname">{name}{fin}</div><div class="lsound">sound: {sound}</div>{note_html}</td>
<td style="width:54pt"><div class="pref">{g}</div><div class="preflab">print</div></td>
</tr></table>
{"".join(rows)}
</div>'''

def word_row(he, tl, en):
    model = ("&nbsp;" * 6).join([he, he])
    return f'''<div class="wrow">
<div class="wcap"><span class="prn">{he}</span> <span class="en"><b class="tl">{tl}</b> — {en}</span></div>
<div class="wline"><span>{model}</span></div>
</div>'''

alphabet_cur = "אבגדהוזחטיכךלמםנןסעפףצץקרשת"

html = ['<html><head><meta charset="utf-8"></head><body>']

# ---- cover
html.append(f'''<div class="cover">
<div class="kicker">The 80/20 Hebrew Method · Supplement</div>
<h1>Hebrew Cursive<br/>Practice Packet</h1>
<div class="he-big">כתב יד</div>
<div class="sub">ktav yad — the handwriting Israelis actually use.<br/>
22 letters + 5 finals, traced to blank, plus your Week 1–2 words.</div>
<div class="strip">{alphabet_cur}</div>
<div class="by">Scott Mayer</div>
</div>''')

# ---- how to use
html.append(f'''<div>
<h2>How to use this packet</h2>
<div class="box"><b>10 minutes a day.</b> Trace the gray letters, then fill the empty boxes from memory.
Always write <b>right to left</b> — start from the rightmost box. Say the letter's <b>sound</b> (not its name)
out loud every time you write it; your hand and ear should learn together.</div>
<p>Israelis read print but <i>write</i> cursive — street Hebrew, notes, forms, your future tutor's corrections.
Print letters are for recognition (that's the course's reading track); this packet is for your hand.
Aim for <b>legible and quick</b>, not beautiful. Cursive exists because it's faster: almost every letter is one stroke.</p>

<h3>How letters sit on the line</h3>
<p>Every box has a light <span style="color:#3a6ea5">top guide</span> and a darker <b>baseline</b>. Letters hang between
the two and sit on the baseline. Four letters dive deep <b>below</b> it: <span class="cur" style="font-size:14pt">נ ק ך ן</span>
— regular nun really does dive, as real Israeli hands consistently do; final mem and tav dip a little. The tall letters rise
<b>above</b> the top guide: <span class="cur" style="font-size:14pt">א ל ף ץ</span> (with צ ג ט more modest) — cursive final fe and
final tzadi sweep <i>upward</i> with no tail below, the opposite of print.</p>

<h3>Reading the stroke diagrams</h3>
<p>Each letter's boxed diagram is traced from this packet's own letterforms. The
<b style="color:#2e7d4f">green dot</b> is where your pen lands — follow the arrows from there.
Letters written in two strokes (alef, gimel, he, tzadi, kuf) add a <b style="color:#a63a4f">red dot</b> where
stroke two begins. Hebrew has no rigid stroke order the way Chinese does; these arrows follow the
usual Israeli classroom habit — start at the top, pull down and to the left, one motion per stroke.</p>

<h3>Look-alikes — the classic mix-ups</h3>
<table class="look">
<tr><th>Cursive</th><th>Letters</th><th>How to tell them apart</th></tr>
<tr><td class="cur">י ו ן</td><td>yod · vav · nun sofit</td><td>Same stroke, different length: yod hangs high, vav reaches the line, final nun plunges below it.</td></tr>
<tr><td class="cur">ח ת</td><td>khet · tav</td><td>Both look like an <i>n</i> — tav adds a small flick at its bottom-left foot.</td></tr>
<tr><td class="cur">ס ם</td><td>samekh · mem sofit</td><td>Both closed: samekh is a plain ring; final mem hangs a small tail from its left side.</td></tr>
<tr><td class="cur">כ ב</td><td>khaf · bet</td><td>Khaf is a smooth c-curve; bet ends on a flat base.</td></tr>
</table>
<p class="note" style="margin-top:8pt">Model letterforms in this packet are set in Ktav Yad CLM (Culmus Project) — the classic Israeli textbook cursive.</p>
</div>''')

# ---- letters, 3 per page
for i, (g, name, sound, is_final, note) in enumerate(LETTERS):
    if i % 3 == 0:
        html.append('<div class="pagebreak"></div>')
        if i == 0:
            html.append('<h2>The letters — trace, then write</h2>')
    html.append(letter_block(g, name, sound, is_final, note, i))

# ---- words
for i, (he, tl, en) in enumerate(WORDS):
    if i % 7 == 0:
        html.append('<div class="pagebreak"></div>')
        cont = "" if i == 0 else " (continued)"
        html.append(f'<h2>Real words — Week 1–2 vocabulary{cont}</h2>'
                    '<p class="note">Print form shown for reference; copy the gray cursive model leftward along the line.</p>')
    html.append(word_row(he, tl, en))

# ---- free practice
html.append('<div class="pagebreak"></div><h2>Free practice</h2>'
            '<p class="note">Drill whatever felt shaky — or write this week\'s vocab from memory.</p>')
for _ in range(12):
    html.append('<div class="row" style="margin-bottom:6pt">' + '<div class="cell"></div>'*8 + '</div>')

html.append('</body></html>')

out = sys.argv[1] if len(sys.argv) > 1 else "cursive.pdf"
weasyprint.HTML(string="".join(html)).write_pdf(out, stylesheets=[weasyprint.CSS(string=CSS)])
print("built", out)
