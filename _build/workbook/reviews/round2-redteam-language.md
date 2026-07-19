# Round 2 — Redteam: Language Audit

**Date:** 2026-07-17 · **Scope:** all 60 files touched in Round 2 read in full (incl. 901–904 item-by-item vs their day files), 8-file untouched regression sample (106, 112, 118, 206, 212, 306, 312, 405), and automated sweeps over all 94 files.
**Method:** every Round-1 finding re-verified against the current file text (not the fixlog's claim); every rewritten exercise (rotations 209/213/219/221, 404 B, 406 B, 408 B, 410 B/D, warm-up re-seeds 302/304/308/310/314, all new footnotes and Mock-fix seeds) re-derived from prompt → answer against files 03/04/05; all 4-form grids/banks re-checked cell-by-cell against file 05; circled-miss and tutor-ledger conventions grepped for exact-text 1:1 coverage (34 day files ↔ 34 key lines; 22 tutor feet). Regex sweeps: nikud (U+0591–05C7) none · digits in `.tl` none · any "c" in `.tl`/keys none (Hebrew) · past/future forms (haya/yihye/-ti classes) none outside sanctioned hevanti/lakhzor/da'ati chunks · caps inside multi-word running `.tl` spans: 4 hits, all legitimate isolated-list items (303, 311, 401, 409). `checks.py`: OK, 94 files.

---

## Round-1 closure table

| # | Round-1 finding (short) | Status |
|---|---|---|
| 1 | 902 D21 B3 "(f) tzama" | **FIXED** — feminine alt deleted; dialogue is ata-locked; "tzama" absent from all 94 files |
| 2 | 901 D4 D2 "saBAba!" | **FIXED** — "sababa!" |
| 3 | 901 D5 C6 "REga, ani khoshev." | **FIXED** — lowercase rega in the sentence key |
| 4 | 901 D7 D1–2 "Ima / Aba" | **FIXED** — "ima", "aba" |
| 5 | 902 D22 B5–6 boker/erev uncapped | **FIXED** — "BOker", "Erev" |
| 6 | 902 D25 B numbers uncapped | **FIXED** — SHEva, SHTAyim, Eser, ARba (+ D read-it consistent) |
| 7 | 902 D27 B6 "elef" | **FIXED** — "Elef" |
| 8 | 903 D44 B2 "mitkaLEakh" | **FIXED** — lowercase in running frame |
| 9 | Bank-caps echoed into running keys (D50/D52/D56/D70) | **FIXED** — all eight fills lowercase; banks keep caps |
| 10 | 101 A5 "lekhem" uncapped | **FIXED** — "LEkhem" |
| 11 | Six masculine-only "we" keys | **FIXED** — D21 A2, D22 C3, D40 C4 now "/ (f) …"; D27 C and D31 C were rebuilt as locked-gender rotations (no unmarked "we" prompt remains); D31 B5 now "nos'im / (f) nos'ot" |
| 12 | 901 D13/D17 E no (f:) tag | **FIXED** — both models tagged |
| 13 | Gender-contradictory alternatives (904 D66 B3–4, 902 D28 B6, 904 D68 D1) | **FIXED** — D66 B3–4 masculine-lock note printed; D28 B rebuilt (8→7, no clash); D68 D1 lock note + E "(f: ovedet)" |
| 14 | 213/215 demand nosea forms before D34 | **FIXED** — 213 B prints the file-05 4-form bank + reworded footnote ("copy any form… full grid work comes Wednesday"); 215 C6 recast to hu |
| 15 | roe/shomea unlicensed (304/305/306/312 + keys) | **FIXED** — 304 C footnote "ride in from the verb tables (Tier 2) — yours from today on" licenses D46 forward; all later uses postdate it |
| 16 | "than = mi-" untaught (308/309/312) | **FIXED** — 308 C footnote "than = mi- (me- before ha-)" with both examples; 309/312 uses postdate it |
| 17 | "be-eize sha'a" | **FIXED** — 301 B and 903 D48 C1 both "be-eizo sha'a" |
| 18 | 902 D20 duplicate entries | **FIXED** — merged into one entry |
| 19 | 101 footnote wrongly includes toda raba | **FIXED** — "Items 3–5 and 7–8" |
| 20 | 902 D24 C3 bad alternative | **FIXED** — only "at rotza od kafe?" |
| 21 | "Tel Aviv / New York" spellings in 309 | **FIXED** — "tel aviv", "nyu york" |
| 22 | "ha-mezeg avir" (303/305) | **FIXED** — "eikh mezeg ha-avir hayom?" / "mezeg ha-avir hayom…" |
| 23 | "mesakhek sport" (313) | **FIXED** — "ani mesakhek/mesakheket kaduregel be-shabat" (+ D56 A1/key aligned) |
| 24 | 903 D60 A1 "le-khadar kosher" | **FIXED** — "la-khadar kosher" (consistent with 408 B2) |
| 25 | 207 E phone number needs efes | **FIXED** — task now counts desk objects; "efes" absent from all files |
| 26 | "ma she-" untaught (308 B3, 310 A2) | **FIXED** — 308 B footnote marks it a frozen chunk; D52 production item now licensed |

**Closure: 26 / 26 FIXED · 0 MIS-FIXED · 0 NOT-FIXED.** No fix introduced a wrong Hebrew form; the four rotated exercises (209 C/D, 213 C, 219 C, 221 D) and their rewritten keys match 1:1 and agree with file 05 in every cell checked.

---

## New findings

### SEV1 — wrong Hebrew / wrong answer
*None found.*

### SEV2 — convention violations
1. `902-answers-p2.html` · Day 27 · A · item 1 · key "sheva, shmone, tesha" for the isolated prompt "Seven, eight, nine (the words)" misses file-04 stress caps — the same key file's D25 B/D was just re-capped for exactly this class (SHEva… Eser) · fix: "SHEva, shmone, TEsha".
2. `408-day68.html` · Day 68 · E (glue tick-list) + `409-day69.html` · Day 69 · A (stall-move list) · "zot omeret" printed without its file-04 caps (#329 zot o**ME**ret) while adjacent same-class items in the same lists carry theirs (be'Etzem, ke'Ilu / REga, ani khoshev) · fix: "zot oMEret" in both isolated lists (note: lowercase in #377's "ma zot omeret ___?" is correct and untouched).

### SEV3 — gloss / polish
3. `904-answers-p4.html` · Day 64 · D · item 3 · "at makira et akhot sheli?" — et with bare "akhot sheli"; the course's only taught definite-possessive shape is ha-X sheli (file 06 D13 "et ha-mishpakha sheli"; 902 D22 A5 "ha-akhot sheli") · fix: "et ha-akhot sheli".
4. `105-day05.html` (א word↔sound match), `108-day08.html` (א letter↔sound), `110-day10.html` (א finals↔base), `112-day12.html` (א letter↔sound) · closed matching tasks have no key lines while the analogous read-it rows all gained keys in Round 2 · fix: add one-line 901 keys (e.g. "Day 5 · א ken–כן · lo–לא · YALla–יאללה · bai–ביי") or print a self-check the way circle-counts do ("you should find N").

---

## Counts

**New findings: SEV1 = 0 · SEV2 = 2 · SEV3 = 2 · total 4, across 5 files (902, 408, 409, 904, 105/108/110/112 grouped).**

Verified clean in this round (beyond the closure table): all new C/D rotations and their keys (209, 213, 219, 221); 404's 10-question grid (stems CAPS-verbatim per file 04, 10 key models incl. the eize/eizo agreement pair); 406's labeled 4-form blanks and /10 scoring; 213's printed nosea bank (file-05 verbatim); 207's new E task; 201's uga footnote (the page's 12-word split is self-consistent: the twelve items drilled today + uga marked as tomorrow's, te/mitz/bira/yayin/glida deferred to D21+ worksheets); the five re-seeded warm-ups (302/304/308/310/314) 1:1 with keys; all new footnotes read against files 04/05/06; Kit-v2 box (410); topic bank (409, MEzeg avir caps correct); all Mock-fix seeds (401/404/407/408 ×2 each, 500 debrief line, 904 numbering note); mekave key surfaced (904 D61); circled-miss and tutor-feet conventions exact-text and 1:1 everywhere; Friday /20 vs mock-week /10 vs D72-none fully consistent (030 note included); 8-file regression sample clean.

---

## Top-3 residual risks for Round 3

1. **Stress-CAPS seam cases.** The isolated-vs-running doctrine now holds almost everywhere, but each new isolated list is a fresh chance to drop a file-04 cap (this round: D27 A1, zot omeret ×2). Any Round-3 wording edit that touches a bank, match list, read-it, or single-word key should be re-diffed against file 04's bolds before build.
2. **Load-bearing preview footnotes.** roe/shomea (304), "than = mi-" and "ma she-" (308), the nosea bank (213), and the uga cap note (201) each license later, untouched pages (305/306/309/310/312 and the D54/D60 keys). If Round 3 rewords, moves, or trims any of these footnotes, downstream days silently lose their license — treat them as immovable unless the dependents are re-audited.
3. **Untouched-file trust.** Files Round 2 never touched were re-verified only by an 8-file sample plus global sweeps; 402, 411–413, 415–418, 510, 900 and the mock sheets still rest on their Round-1 clean status. Round 3's PDF-level QA should re-run the mechanical sweeps (nikud, digits, "c", -ti forms, caps-in-running) on the final text and spot-check key↔exercise numbering in the rendered PDF, where RTL runs, hyphenation, and column breaks can create errors no source-level audit sees.
