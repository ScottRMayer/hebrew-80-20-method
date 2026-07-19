#!/usr/bin/env python3
import re, os, sys
import genanki

ROOT = "/sessions/kind-happy-albattani/mnt/20 Hebrew Learning"
VOCAB = os.path.join(ROOT, "04-CORE-VOCABULARY-400.md")
VERBS = os.path.join(ROOT, "05-VERB-TABLES.md")

def strip_md(s):
    return s.replace("**", "").replace("&nbsp;", " ").strip()

def parse_vocab():
    words = []; week = None
    for line in open(VOCAB, encoding="utf-8"):
        m = re.match(r"##\s*Week\s*(\d+)", line)
        if m: week = int(m.group(1)); 
        if "Repair Kit" in line and line.startswith("##"): week = 12
        cells = [c.strip() for c in line.split("|")]
        if len(cells) >= 7 and re.match(r"^\d+$", cells[1]):
            words.append(dict(num=int(cells[1]), he=strip_md(cells[2]), tl=strip_md(cells[3]),
                              en=strip_md(cells[4]), typ=strip_md(cells[5]), week=week or 1))
    return words

def parse_verbs():
    forms = {}
    for line in open(VERBS, encoding="utf-8"):
        cells = [c.strip() for c in line.split("|")]
        if len(cells) >= 8:
            en=strip_md(cells[1]); m=strip_md(cells[2]); f=strip_md(cells[3])
            mpl=strip_md(cells[4]); fpl=strip_md(cells[5]); he=strip_md(cells[6])
            if en.lower() in ("verb","meaning") or not m or m in ("---","m"): continue
            if set(m) <= set("-:") or set(en) <= set("-:"): continue
            key = re.sub(r"\s*\(.*?\)", "", m).strip().lower()
            if key: forms[key] = dict(m=m,f=f,mpl=mpl,fpl=fpl,he=he,en=en)
    return forms

vocab = parse_vocab(); verbforms = parse_verbs()
print("parsed", len(vocab), "vocab words;", len(verbforms), "verb conjugations")

CSS = """
.card{font-family:-apple-system,Roboto,Arial,sans-serif;font-size:21px;text-align:center;color:#1b2430;padding:16px;}
.en{font-size:26px;font-weight:700;color:#0f3a5f;}
.hint{font-size:15px;color:#5f6c79;margin-top:6px;}
.he{font-family:"Noto Sans Hebrew","Arial Hebrew","David",serif;font-size:46px;direction:rtl;color:#0f3a5f;margin:8px 0;}
.tl{font-size:27px;color:#0e6a8c;font-style:italic;font-weight:600;}
.forms{font-size:24px;color:#0e6a8c;line-height:1.8;}
.forms b{color:#0f3a5f;font-style:normal;}
.lbl{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#a6790a;font-weight:700;}
.prompt{font-size:13px;color:#8a95a0;margin-top:14px;}
hr{border:0;border-top:1px solid #d8dee6;margin:14px 0;}
.wk{font-size:12px;color:#9aa4ae;margin-top:12px;}
.nightMode .en,.night_mode .en{color:#eef4fb;}
.nightMode .hint,.night_mode .hint{color:#aeb9c4;}
.nightMode .he,.night_mode .he{color:#ddeaf6;}
.nightMode .tl,.night_mode .tl{color:#79d0ea;}
.nightMode .forms,.night_mode .forms{color:#79d0ea;}
.nightMode .forms b,.night_mode .forms b{color:#eef4fb;}
.nightMode .lbl,.night_mode .lbl{color:#e0b64a;}
.nightMode .prompt,.night_mode .prompt{color:#8b97a3;}
.nightMode hr,.night_mode hr{border-top:1px solid #3a4650;}
.nightMode .wk,.night_mode .wk{color:#7d8894;}
"""

word_model = genanki.Model(1607392911, "80/20 Hebrew Word (v2)",
    fields=[{"name":"English"},{"name":"Hebrew"},{"name":"Translit"},{"name":"Hint"},{"name":"Week"}],
    templates=[{"name":"Recall",
        "qfmt":'<div class="en">{{English}}</div>{{#Hint}}<div class="hint">{{Hint}}</div>{{/Hint}}<div class="prompt">Say it aloud in Hebrew, then flip</div>',
        "afmt":'{{FrontSide}}<hr><div class="he">{{Hebrew}}</div><div class="tl">{{Translit}}</div><div class="wk">Week {{Week}}</div>'}],
    css=CSS)

verb_model = genanki.Model(1607392912, "80/20 Hebrew Verb (v2)",
    fields=[{"name":"English"},{"name":"HebRoot"},{"name":"SingM"},{"name":"SingF"},{"name":"PlurM"},{"name":"PlurF"},{"name":"Week"}],
    templates=[
        {"name":"Singular (m/f)",
         "qfmt":'<div class="lbl">Verb &middot; singular</div><div class="en">to {{English}}</div><div class="hint">Say both: I (m) &middot; I (f)</div><div class="prompt">Say them aloud, then flip</div>',
         "afmt":'{{FrontSide}}<hr><div class="he">{{HebRoot}}</div><div class="forms"><b>{{SingM}}</b> (m) &nbsp;/&nbsp; <b>{{SingF}}</b> (f)</div><div class="wk">Week {{Week}}</div>'},
        {"name":"Plural (m/f)",
         "qfmt":'<div class="lbl">Verb &middot; plural</div><div class="en">to {{English}}</div><div class="hint">Say both: they (m) &middot; they (f)</div><div class="prompt">Say them aloud, then flip</div>',
         "afmt":'{{FrontSide}}<hr><div class="forms"><b>{{PlurM}}</b> (m) &nbsp;/&nbsp; <b>{{PlurF}}</b> (f)</div><div class="wk">Week {{Week}}</div>'}],
    css=CSS)

def gender_hint(typ):
    t = typ.lower()
    if "f.pl" in t: return "noun - feminine plural"
    if "m.pl" in t: return "noun - masculine plural"
    if "n(f)" in t: return "noun - feminine"
    if "n(m/f)" in t: return "noun - m/f"
    if "n(m)" in t: return "noun - masculine"
    return {"adj":"adjective (m. form)","adv":"adverb","prep":"preposition","pron":"pronoun",
            "conj":"connector","q":"question word","num":"number","phr":"phrase"}.get(t,"")

def pos_tag(typ):
    t = typ.lower()
    if "n(" in t: return "noun"
    return {"adj":"adjective","adv":"adverb","prep":"preposition","pron":"pronoun","conj":"connector",
            "q":"question","num":"number","phr":"phrase","v":"verb"}.get(t,"word")

deck = genanki.Deck(2059400110, "80-20 Hebrew Method")
n_word = n_verb = 0
for w in vocab:
    wtag = "week-%02d" % w["week"]
    key = re.sub(r"\s*\(.*?\)", "", w["tl"]).strip().lower()
    vf = verbforms.get(key)
    if w["typ"].lower() == "v" and vf:
        deck.add_note(genanki.Note(model=verb_model, sort_field=w["en"],
            fields=[w["en"], vf["he"], vf["m"], vf["f"], vf["mpl"], vf["fpl"], str(w["week"])],
            tags=[wtag,"verb"]))
        n_verb += 1
    else:
        deck.add_note(genanki.Note(model=word_model, sort_field=w["en"],
            fields=[w["en"], w["he"], w["tl"], gender_hint(w["typ"]), str(w["week"])],
            tags=[wtag, pos_tag(w["typ"])]))
        n_word += 1

out = sys.argv[1] if len(sys.argv) > 1 else "deck.apkg"
genanki.Package(deck).write_to_file(out)
print("wrote", out, os.path.getsize(out), "bytes")
print("word notes:", n_word, "verb notes:", n_verb, "total cards:", n_word + 2*n_verb)
