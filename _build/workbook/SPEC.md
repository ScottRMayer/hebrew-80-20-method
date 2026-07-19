# WORKBOOK SPEC — The 80/20 Hebrew Method: Workbook
This is the binding spec for every agent working on the workbook. Read it fully before writing or reviewing anything.

## 1. Product
A print-ready PDF companion to the 90-day course: one write-in worksheet set per study day (all 78), plus progress tracking, mock-gauntlet score sheets, and a back-of-book answer key. Built from `_build/workbook/sections/*.html` (3-digit-prefix sort order) via WeasyPrint, styled by `../style.css` + `workbook.css`.

**The workbook DRILLS, it does not TEACH.** The 201-pp coursebook teaches. Max one setup line per exercise. No explanations of grammar — a worksheet is prompts + blank space. Worksheets are the "pencil arm" of the existing 60-minute day (10–15 min, during the drill/output/log blocks) — never extra homework on top.

## 2. Sources (read before writing; paths relative to project root)
- `01-MASTER-PLAN.md` — the 80/20 cut list. NOTHING outside it may appear.
- `02-SYLLABUS-90-DAYS.md` — per-day focus + "New: vocab X–Y" ranges + drill refs. Your worksheet for day N must match day N's focus exactly.
- `03-TRANSLITERATION-KEY.md` — binding orthography.
- `04-CORE-VOCABULARY-400.md` — the ONLY permitted lexicon (verbatim translit + Hebrew).
- `05-VERB-TABLES.md` — the only permitted verb forms + 5 inflected prepositions.
- `06-DRILLS-WEEKS-1-3.md` — drill style to mirror; days 1–18 worksheets align with these drills (complement, don't copy).
- `07-SPACED-REPETITION.md`, `08-IMMERSION-GUIDE.md` — context only.
- `09-GAUNTLET-AND-MOCKS.md` — mock formats + rubric (mock sheets must match EXACTLY).
- `10-STAKES-PLAN.md` — referenced in howto only.

## 3. Hard language rules (redteam will attack these)
1. **Present tense only.** No past/future verb forms anywhere, including the answer key. Time-shifting only via words the course teaches (etmol, makhar, kvar, od lo) once taught.
2. **Closed lexicon.** Every Hebrew word (in translit or script) must exist in file 04 or 05, verbatim form. Exceptions: proper names (Dani, Sara, David, Rina, Yosi, Noa, Tel Aviv, Amerika, New York…), and words file 06 explicitly previews on that day (mark with the same footnote style). Personal-lexicon slots (386–400) appear only as blanks for the learner's own words.
3. **Week gating.** Day N may use only vocab whose syllabus "New:" day ≤ N. Recycling older vocab is REQUIRED (every worksheet mixes ≥3 items from ≥2 prior weeks — SRS on paper).
4. **Transliteration** exactly per file 03: kh (never ch), tz, ' for alef/ayin catch. **Stress-CAPS convention (binding, matches course files):** file-04 CAPS verbatim ONLY where a word stands isolated (vocab-style items, grid stems/cells, word banks, single-word key answers); lowercase inside running sentences/dialogues/frames (course precedent: file 02 "ba-boker ani shote kafe", file 06 "beseder, toda!"). Never re-CAPS running text.
   **Friday scoring convention:** normal weeks self-test /20; mock weeks (D60, D66) /10 mini-test — the mock's /20 rubric is the real score; D72 has no self-test.
5. **Gender is drilled, not defaulted.** Production prompts give both speaker forms `m / (f)`. Conjugation drills force all 4 forms (m / f / mpl / fpl). Never an exercise answerable only in masculine.
6. **Hebrew script policy** (file 03): recognition only. Script appears ONLY in: (a) tracing rows, weeks 1–3, following the syllabus letter order — framed as a *recognition booster*, explicitly optional, never handwriting-fluency; (b) recognition exercises (letter→sound, circle-the-letter, match script↔translit) using file-04 words verbatim; (c) week 5+ optional "read it" lines pairing Hebrew + translit. All exercises stay answerable from transliteration alone.
7. **No new content.** No grammar, vocab, or cultural material beyond the course. When in doubt, cut.

## 4. Day-type templates (skeletons in TEMPLATES.html — copy, then fill)
Every day: `<section class="day wb" id="wb-dNN">` with coursebook header (`.day-head`, `.dnum` "Day NN", `.dmeta` week/phase chip + weekday, `.day-focus` from syllabus). Then by type:

**S — Standard day** (most days): target 2 pages.
- A · Warm-up recall — 5 En→He prompts from YESTERDAY + earlier (write on `.blank`).
- B · Today's pattern — the day's core mechanic: fill-in table, 4-form conjugation grid, transform drill, or agreement snap. 6–10 items.
- C · Translate — 6 En→translit sentences, cumulative vocab, both genders.
- D · Dialogue / recognition — complete a short dialogue (blanks) OR script-recognition task (weeks 1–4ish).
- E · Say it, then write it — self-talk prompt + 2–3 sentence frames; "speak first, write after" instruction.
- Script row (weeks 1–3 only, letters of that day per syllabus W1: א ב ג ד ה ו ז ח ט י כ ל, W2: מ נ ס ע פ צ ק ר ש ת ך ם ן ף ץ, W3: read-your-vocab lines).
- Foot: log line (1 ruled line) + checkboxes: Anki □ · Drill aloud □ · Immersion □.

**T — Tutor day** (per syllabus: D20,23,26,29,32,35,38,41,43,45,47,49,51,53,55,57,61,63,67,69,73,75): 1 page.
- Agenda card — write 3 things to say + 2 questions to ask (ruled lines, translit).
- Pre-learn box when syllabus says so (e.g. D43 vocab 233–242): 4-form warm-up on the new verbs.
- During: tally boxes — repair phrases used ▢▢▢▢▢ · English words ▢ · partner repeats ▢.
- Debrief — the 3 breakdowns: "what I tried to say / what came out / better version" grid + "drill each ×5" checkbox.

**F — Integration Friday** (D6,12,18,24,30,36,42,48,54,60,66,72): 2 pages.
- Weekly self-test, scored /20: A translate 5 · B conjugate/agree 5 · C build questions 5 · D production checklist 5. Score box + guidance: "≥16 clean · 12–15 redo weak drills · <12 repeat before advancing (diagnostic — course gates stay the recordings/mocks)."
- Checkpoint box — that week's recording task (from syllabus) + "sent to partner □".
- Week scorecard — Anki streak, tutor sessions done, breakdowns fixed.

**M — Mock day** (D59, D65, D71): pre-mock checklist + pointer to score sheet in 500/510 + post-mortem worksheet (5 worst moments → better version → ×10 drill checkboxes) matching file 09's debrief protocol.

**P — Special**: D58 patch day (rebuild-5-weakest worksheet), D62 personal-lexicon builder (15 slots: my word / translit / Anki card written □ — verified via Pealim □), D64 question-mastery, D72 post-mortem, D74 fluency-laps log, D76–78 taper (light, half-page each).

## 5. Answer key
- Files 901–904 (one per part). Entry format: `Day NN · A: 1. ani rotze/rotza …` Compact, `.anskey` class, two-column.
- Every closed item (A–D, self-tests) has an answer. Open items (E, agenda cards) get a labeled *model answer* only when useful.
- Where both genders are valid, key shows both: `rotze / (f) rotza`. Where multiple answers valid, key lists the taught ones.

## 6. Files & ownership
```
000-cover.html 010-copyright.html 020-toc.html(placeholder) 030-howto.html 040-tracker.html   → W1
100-part1.html 101-day01 … 118-day18  +  901-answers-p1.html                                   → W1
200-part2.html 201-day19 … 224-day42  +  902-answers-p2.html                                   → W2
300-part3.html 301-day43 … 318-day60  +  903-answers-p3.html                                   → W3
400-part4.html 401-day61 … 418-day78  500-mocks.html 510-gauntlet.html 904-answers-p4.html 900-answers.html → W4
```
Numbering: part 2 file = 200+(N−18), part 3 = 300+(N−42), part 4 = 400+(N−60). Parts mirror course phases exactly: 1 Foundation (W1–3), 2 Engine (W4–7), 3 Volume (W8–10), 4 Gauntlet Prep (W11–13).

## 7. Mechanics
- HTML fragments only (no doctype/head/body). Entities for special chars OK; UTF-8 Hebrew fine.
- Use ONLY classes from ../style.css + workbook.css. No inline styles except trivial margins.
- Keep each file < 10 KB if possible. After writing your files run the NUL/size check:
  `cd "/sessions/intelligent-beautiful-mayer/mnt/20 Hebrew Learning/_build/workbook/sections" && for f in <yourfiles>; do wc -c "$f"; grep -qP '\000' "$f" && echo "NUL IN $f"; done`
  Strip NULs: `tr -d '\000' < f > tmp && mv tmp f`.
- Self-check before finishing: `python3 "/sessions/intelligent-beautiful-mayer/mnt/20 Hebrew Learning/_build/workbook/checks.py"` and fix everything it reports for YOUR files.
- Do not edit files outside your assignment. Do not edit the course md files, ../style.css, or ../sections/.

## 8. Voice
Coursebook voice: direct, warm, drill-sergeant-meets-coach, zero fluff. Second person. Instructions ≤ 1 line. English for instructions, translit for Hebrew. Never say "Ferriss"; author is Scott Mayer; brand is "The 80/20 Hebrew Method".
