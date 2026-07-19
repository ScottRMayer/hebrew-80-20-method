#!/usr/bin/env python3
"""Workbook integrity checker. Run from anywhere: python3 checks.py [--strict]
Checks: file coverage, NULs, tag balance, exercise/answer pairing, lexicon compliance,
English-in-tl lint, exercise/key parity, book-wide convention counts.
"""
import glob, os, re, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
SECT = os.path.join(HERE, "sections")
issues = []

def issue(f, msg): issues.append(f"[{os.path.basename(f) if f else '-'}] {msg}")

def expected_files():
    exp = ["000-cover.html","010-copyright.html","020-toc.html","030-howto.html","040-tracker.html",
           "100-part1.html","200-part2.html","300-part3.html","400-part4.html",
           "500-mocks.html","510-gauntlet.html","900-answers.html",
           "901-answers-p1.html","902-answers-p2.html","903-answers-p3.html","904-answers-p4.html"]
    for d in range(1,19):   exp.append(f"{100+d:03d}-day{d:02d}.html")
    for d in range(19,43):  exp.append(f"{200+d-18:03d}-day{d:02d}.html")
    for d in range(43,61):  exp.append(f"{300+d-42:03d}-day{d:02d}.html")
    for d in range(61,79):  exp.append(f"{400+d-60:03d}-day{d:02d}.html")
    return exp

PREFIXES = ("ve-","she-","be-","le-","mi-","ha-","la-","ba-","me-","u-","ke-","kshe-")
EXTRA_ALLOW = {
    "dani","sara","david","rina","yosi","noa","scott","maya","tel","aviv","yisra'el","amerika",
    "nyu","york","london","anki","italki","pealim","morfix","dan","tamar","omer",
    "alef","bet","vet","gimel","dalet","he","vav","zayin","khet","tet","yod","kaf","khaf","lamed",
    "mem","nun","samekh","ayin","pe","fe","tzadi","kuf","resh","shin","sin","tav","sofit",
}
def norm(tok):
    t = tok.lower().strip("-·.…!?,:;()\"'")
    return t

def load_lexicon():
    lex = set()
    for fn in ("04-CORE-VOCABULARY-400.md","05-VERB-TABLES.md","03-TRANSLITERATION-KEY.md","06-DRILLS-WEEKS-1-3.md"):
        p = os.path.join(ROOT, fn)
        if not os.path.exists(p): continue
        txt = open(p, encoding="utf-8").read()
        txt = txt.replace("**","")
        for m in re.finditer(r"[A-Za-z][A-Za-z'\-]*", txt):
            w = norm(m.group(0))
            if w: lex.add(w)
    return lex | EXTRA_ALLOW

def check_tl_tokens(f, txt, lex):
    for m in re.finditer(r'<span class="tl">(.*?)</span>', txt, re.S):
        content = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        for tok in re.findall(r"[A-Za-z][A-Za-z'\-]*", content):
            w = norm(tok)
            if not w or w in lex or len(w) <= 1: continue
            stripped = w
            changed = True
            while changed:
                changed = False
                for p in PREFIXES:
                    if stripped.startswith(p) and len(stripped) > len(p)+1:
                        stripped = stripped[len(p):]; changed = True
            if stripped in lex: continue
            issue(f, f"unknown translit token: '{tok}' (context: …{content.strip()[:60]}…)")

ENGLISH_STOP = {"the","and","your","with","for","what","where","when","how","this","that","are",
    "then","write","aloud","say","answer","copy","circle","name","someone","something",
    "yesterday","today","tomorrow","please","speaking","picture","photo"}

def check_english_in_tl(f, txt):
    for m in re.finditer(r'<span class="tl">(.*?)</span>', txt, re.S):
        content = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        for tok in re.findall(r"[A-Za-z][A-Za-z'\-]*", content):
            if norm(tok) in ENGLISH_STOP:
                issue(f, f"English inside .tl span: '{tok}' (…{content.strip()[:50]}…)")

def check_day(f, txt, n):
    if f'id="wb-d{n:02d}"' not in txt: issue(f, f"missing id wb-d{n:02d}")
    if f"Day {n}<" not in txt and f"Day {n} " not in txt and f"Day&nbsp;{n}" not in txt:
        issue(f, f"header does not show Day {n}")
    lets = re.findall(r'<span class="exlet">([A-Zא-ת&#;x0-9]+)</span>', txt)
    if not lets: issue(f, "no exercises found")

def check_answers(day_files, ans_files):
    closed = {}
    for f, n in day_files:
        txt = open(f, encoding="utf-8").read()
        for let in re.findall(r'<span class="exlet">([A-D])</span>', txt):
            closed.setdefault(n, set()).add(let)
    ans_txt = " ".join(open(f, encoding="utf-8").read() for f in ans_files)
    for n, lets in sorted(closed.items()):
        for let in sorted(lets):
            pat = rf"Day {n} ?&middot; ?{let}|Day&nbsp;{n} ?&middot; ?{let}|Day {n} · {let}|Day {n} ?&middot; ?[A-C]&ndash;[C-D]|<!-- Day {n} · {let} -->|<!-- Day {n} &middot; {let} -->"
            if not re.search(pat, ans_txt):
                issue(None, f"answer key missing Day {n} · {let}")

def check_parity(day_files, ans_files):
    ans_txt = " ".join(open(p, encoding="utf-8").read() for p in ans_files)
    for f, n in day_files:
        txt = open(f, encoding="utf-8").read()
        blocks = re.split(r'(?=<div class="exhead">)', txt)
        for b in blocks:
            mm = re.match(r'<div class="exhead"><span class="exlet">([A-D])</span>', b)
            if not mm: continue
            let = mm.group(1)
            if "<table" in b: continue
            ols = re.findall(r'<ol class="exlist">(.*?)</ol>', b, re.S)
            if len(ols) != 1: continue
            li_n = len(re.findall(r"<li[ >]", ols[0]))
            inline = [int(x) for x in re.findall(r"(?:^|[\s>;])(\d{1,2})\.", re.sub(r"<[^>]+>", " ", html.unescape(ols[0])))]
            vals = [int(x) for x in re.findall(r'value="(\d+)"', ols[0])]
            n_items = max([li_n] + inline + vals)
            km = re.search(rf"<b>Day {n} (?:&middot;|·) ?{let}</b>(.*?)</p>", ans_txt, re.S)
            if not km: continue
            key_body = km.group(1)
            if re.search(r"open\s*&mdash;|open\s*—", key_body): continue
            nums = {int(x) for x in re.findall(r"(?:^|[\s>(;])(\d{1,2})\.", key_body)}
            if not nums: continue
            n_key = max(nums)
            if n_key != n_items:
                issue(f, f"parity Day {n}·{let}: {n_items} items vs key max {n_key}")

def check_conventions():
    sdays = tutor = 0
    for p in glob.glob(os.path.join(SECT, "*.html")):
        t = open(p, encoding="utf-8").read()
        sdays += t.count("yesterday's circled miss:")
        tutor += t.count("Copy tonight's breakdowns to the tracker ledger.")
    if sdays != 34: issue(None, f"circled-miss lines: {sdays} (expected 34)")
    if tutor != 22: issue(None, f"tutor ledger feet: {tutor} (expected 22)")

def main():
    exp = expected_files()
    have = sorted(os.path.basename(p) for p in glob.glob(os.path.join(SECT, "*.html")))
    for e in exp:
        if e not in have: issue(None, f"MISSING FILE {e}")
    for h in have:
        if h not in exp: issue(None, f"unexpected file {h}")
    lex = load_lexicon()
    day_files = []
    for p in sorted(glob.glob(os.path.join(SECT, "*.html"))):
        b = os.path.basename(p)
        raw = open(p, "rb").read()
        if b"\x00" in raw: issue(p, "CONTAINS NUL BYTES")
        txt = raw.decode("utf-8", "replace")
        for tag in ("section","div","table","tr","td","ol","ul","li","span","p"):
            o = len(re.findall(rf"<{tag}[ >]", txt)); c = len(re.findall(rf"</{tag}>", txt))
            if o != c: issue(p, f"tag imbalance <{tag}>: {o} open / {c} close")
        m = re.match(r"\d{3}-day(\d{2})\.html", b)
        if m:
            n = int(m.group(1)); day_files.append((p, n))
            check_day(p, txt, n)
        check_tl_tokens(p, txt, lex)
        check_english_in_tl(p, txt)
    ans = sorted(glob.glob(os.path.join(SECT, "9*answers-p*.html")))
    if day_files and ans:
        check_answers(day_files, ans)
        check_parity(day_files, ans)
    check_conventions()
    if issues:
        print(f"{len(issues)} ISSUE(S):")
        for i in issues: print(" -", i)
        sys.exit(1)
    print(f"OK — {len(have)} files, no issues")

if __name__ == "__main__":
    main()
