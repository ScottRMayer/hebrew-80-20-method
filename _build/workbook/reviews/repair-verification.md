# Repair Verification — Final Fresh-Eyes Gate

Verifier report on the executed repair plan (`repair-plan.md`). Method: every plan edit re-located in the current files and compared verbatim; all NEW Hebrew re-derived independently against `04-CORE-VOCABULARY-400.md` / `05-VERB-TABLES.md` (incl. the inflected-preposition table); regression battery run (checks.py, greps, NUL sweep, coherence reads). No implementer deviation logs were found in `reviews/` — none were needed: every edit matches the plan text exactly.

**Verdict: PASS.** Landed 70/70 edit units · Lens-2: all correct (0 defects, 3 recorded observations) · Lens-3: all green.

---

## Lens 1 — LANDED (70 edit units)

| # | ID | File | Status |
|---|---|---|---|
| 1 | W1a·E1 kone+meshalem grid rows | wb `301-day43.html` | OK |
| 2 | W1a·E2 match shrunk to shower·work out·run (3 items) | wb `301-day43.html` | OK |
| 3 | W1a·key Day 43·A (7-verb grid + 3-item match) | `903-answers-p3.html` | OK |
| 4 | W1b mekhake 4-form mini after B (D61-mekave format, verified identical) | wb `314-day56.html` | OK |
| 5 | W1b·key Day 56·B "+ mekhake grid: mekhaka, mekhakim, mekhakot" | `903-answers-p3.html` | OK |
| 6 | W1c·E1 menase/ozer/noten/lokeakh grid rows (file-04 order 341–344) | wb `404-day64.html` | OK |
| 7 | W1c·E2 spoken-rep folded into B exmeta; prompt line deleted | wb `404-day64.html` | OK |
| 8 | W1c·E3 translate item "She tells a story about the winter" deleted (D = 5 items) | wb `404-day64.html` | OK |
| 9 | W1c·E4 warm-up swaps: weird→world, maybe→sure/certain (= W3 olam, baTUakh) | wb `404-day64.html` | OK |
| 10 | W1c·key Day 64·A (3. olam · 4. baTUakh) | `904-answers-p4.html` | OK |
| 11 | W1c·key Day 64·C (8 verb rows, verbatim 05:T3) | `904-answers-p4.html` | OK |
| 12 | W1c·key Day 64·D renumbered 1–5 | `904-answers-p4.html` | OK |
| 13 | W2a item: B4 ba→f.pl swapped to yakhol→m.pl | wb `218-day36.html` | OK |
| 14 | W2a·key Day 36·B "4. yekholim" (ba'im retained at 2) | `902-answers-p2.html` | OK |
| 15 | W2b item: A5 "I can't today. (m / f)" | wb `310-day52.html` | OK |
| 16 | W2b·key Day 52·A "5. ani lo yakhol / (f) yekhola hayom." | `903-answers-p3.html` | OK |
| 17 | W2c item: A5 "we (f) can't tomorrow" | wb `408-day68.html` | OK |
| 18 | W2c·key Day 68·A "5. anakhnu lo yekholot makhar" | `904-answers-p4.html` | OK |
| 19 | W3·D28·E1 C4 "Yesterday, today, tomorrow." | wb `210-day28.html` | OK |
| 20 | W3·D28·E2 C5 "Every week, every month, every year — …" | wb `210-day28.html` | OK |
| 21 | W3·D28·key C4/C5 (etmol · khodesh lowercase in running text · shana) | `902-answers-p2.html` | OK |
| 22 | W3·D34 kan — delivered inside C5c im-mini item 3 ("ha-khof kan!") | wb `216-day34.html` + key | OK |
| 23 | W3·D40·E1 C1 "He's smart, but annoyed." | wb `222-day40.html` | OK |
| 24 | W3·D40·E2 C3 "This coffee is bad — terrible!" | wb `222-day40.html` | OK |
| 25 | W3·D40·key C1/C3; C5 "hu bari ve-khazak." untouched as ordered | `902-answers-p2.html` | OK |
| 26 | W3·D52·E1 C2 "Do you (m) have an opinion about this?" | wb `310-day52.html` | OK |
| 27 | W3·D52·E2 C5 "Tea is similar to coffee — but different!" | wb `310-day52.html` | OK |
| 28 | W3·D52·keys C2 (de'a, lekha/lakh) + C5 (dome le- / shone) | `903-answers-p3.html` | OK |
| 29 | W3·D56·E1 C3 "The picture of the mountain is beautiful." | wb `314-day56.html` | OK |
| 30 | W3·D56·key C3 "ha-tmuna shel ha-har yafa." | `903-answers-p3.html` | OK |
| 31 | W3·D66·E1 A1 "Dani is excited today, but dad is worried." | wb `406-day66.html` | OK |
| 32 | W3·D66·E2 A3 "…— what's the reason?" | wb `406-day66.html` | OK |
| 33 | W3·D66·E3 B5 agreement: ha-tshuva ___ (nakhon) | wb `406-day66.html` | OK |
| 34 | W3·D66·keys A1/A3 + B5 "nekhona" (scoring unchanged 5×1) | `904-answers-p4.html` | OK |
| 35 | W4 C block "T3 · ma ani ose ba-avoda — v1" inserted between B and dayfoot | wb `402-day62.html` | OK |
| 36 | W4·key Day 62·C 3-line model | `904-answers-p4.html` | OK |
| 37 | W5 retention line ×11: D6, 12, 18, 24, 30, 36, 42, 48, 54 + minis D60, D66 — identical text, placed after "Anki every day…" inside scorecard div; **D72 correctly excluded** (0 hits) | 11 wb files | OK |
| 38 | C1a ×3 (lines 43, 54, 77 → Day 20) | `01-MASTER-PLAN.md` | OK |
| 39 | C1b ×2 (phase table + myth table → Day 20) | cb `040-method.html` | OK |
| 40 | C1b ×1 "Live tutors begin Day 20 (2×/week)." | cb `120-part2.html` | OK |
| 41 | C1 toc copy "live tutors begin Day 20" | cb `020-toc.html` | OK (consistent) |
| 42 | C2 roster note between Spoken-shortcut and Tier 1 | `05-VERB-TABLES.md` | OK |
| 43 | C2 mirror (= C6·7), after the Spoken-shortcut `<p>`, before Tier 1 `<h2>` | manual line 3661 | OK |
| 44 | C3 passage: 5 `<li>` historical-present rewrite | cb `158-day50.html` | OK |
| 45 | C3 small-print ("Present tense only… kama · medaberet · tzrikha") | cb `158-day50.html` | OK |
| 46 | C4 ×2 be-eize→be-eizo sha'a (agenda + skeleton lines) | cb `151-day43.html` | OK |
| 47 | C5a D34 syllabus clause (+ im inflected…) — vocab range 189–202 intact | `02-SYLLABUS` line 69 | OK |
| 48 | C5a D39 syllabus clause (+ et inflected…) — range 210–221 intact | `02-SYLLABUS` line 77 | OK |
| 49 | C5a D50 syllabus clause (+ al inflected…) — range 271–280 intact | `02-SYLLABUS` line 100 | OK |
| 50 | C5b im box after T1-substitution box, before box-win | cb `136-day34.html` | OK |
| 51 | C5b et box after snap-drill box, before box-win | cb `141-day39.html` | OK |
| 52 | C5b al box after T4 box, before box-win | cb `158-day50.html` | OK |
| 53 | C5c D34·E1 cue "le'an at nosa'at? (downtown)" deleted (B ladder = 3) | wb `216-day34.html` | OK |
| 54 | C5c D34·E2 im-mini (3 items) after B cues | wb `216-day34.html` | OK |
| 55 | C5c D39·E1 table row 8 "yalda…khazak" deleted (B = 7 rows) | wb `221-day39.html` | OK |
| 56 | C5c D39·E2 et-mini (3 items) after B table | wb `221-day39.html` | OK |
| 57 | C5c D39·E3 D41 gate seed "+ ata mevin oti? / at mevina oti?" | wb `223-day41.html` | OK |
| 58 | C5c D50·E1 C5 "He only drinks water." deleted (C = 5 items) | wb `308-day50.html` | OK |
| 59 | C5c D50·E2 al-mini (3 items) after B footnote | wb `308-day50.html` | OK |
| 60 | C5c·key Day 34·B (ladder 3 + im-mini 1–3) | `902-answers-p2.html` | OK |
| 61 | C5c·key Day 39·B (7 pairs + et-mini 1–3) | `902-answers-p2.html` | OK |
| 62 | C5c·key Day 50·B (+ al-mini 1–3) | `903-answers-p3.html` | OK |
| 63 | C5c·key Day 50·C (5 items, shote-rak-mayim entry removed) | `903-answers-p3.html` | OK |
| 64 | C6·1 line 423 → Day 20 | manual | OK |
| 65 | C6·2 line 473 → Day 20 | manual | OK |
| 66 | C6·3 line 592 → Day 20 | manual | OK |
| 67 | C6·4 embedded D34 im clause (line 678) | manual | OK |
| 68 | C6·5 embedded D39 et clause (line 686) | manual | OK |
| 69 | C6·6 embedded D50 al clause (line 706) | manual | OK |
| 70 | C6 NUL cleanup (126-byte block) — manual now 0 NULs, greppable | manual | OK |

Zero DIVERGES. Note on contingencies: none of the stated page-spill contingencies were triggered (D43 tracker-ledger prompt, D56 A5, D34 C6, D39 B7 mora-tova row, D50 A5 all retained) — correct default, since contingencies were conditional on the built page spilling and `checks.py` reports no size violations.

---

## Lens 2 — CORRECT (fresh re-derivation vs files 04/05)

**All new Hebrew verified correct.** Item-level results:

- **Grid forms.** kone/kona/konim/konot (05:T2) · meshalem/meshalemet/meshalmim/meshalmot, mekhake→mekhaka/mekhakim/mekhakot, menase/menasa/menasim/menasot, ozer/ozeret/ozrim/ozrot, noten/notenet/notnim/notnot, lokeakh/lokakhat/lokkhim/lokkhot (all verbatim 05:T3). Key rows match grids; D43's "All 10 new verbs" claim still true (7 grid + 3 match).
- **W2 yakhol.** All three items use the bare-complement frame only (no infinitives): yekholim (D36) · yakhol/yekhola + hayom (D52) · yekholot + makhar (D68) — all 4 forms covered, forms verbatim 05:T1.
- **W3 items + keys.** All 19 words verified present, keyed, legal, and in their own tagged week: etmol/khodesh/shana (D28, W5), kan (D34, W6), ra/atzbani/khakham (D40, W7), de'a/dome/shone (D52, W9), har/tmuna (D56, W10), olam/baTUakh/ozer (D64, W11 — New: D61 for 321/335, D64 grid = ozer's first-ever + 4-form drill), mitragesh/mud'ag/siba/tshuva (D66, W11). Agreement checks pass: ha-tmuna…yafa (f), ha-tshuva nekhona (f), ha-kafe ha-ze ra (m), te dome/shone (m). Derived feminines carry printed precedent: yafa (D31 key "ir yafa"), nekhona (coursebook D39 warm-up "nakhon → nekhona" and snap table "tshuva nekhona" — both verified present). mitragesh/mud'ag stay on 3rd-person masculine subjects and baTUakh is isolated recall — no untaught feminine ever demanded.
- **C5 minis — usage and gender pairings all correct.**
  - im: ata ba iti? / mi nosea itakh? (asked to a woman, m-default verb on mi) / ani holekh//(f) holekhet itkha. Coursebook Q&A person-flips are consistent (at ba'a iti? → ani ba'a itkha). The "just like shel did on Day 8" claim is true (syllabus D8: sheli/shelkha/… 05→prepositions).
  - et: at mevina oti? / ani lo mevin//(f) mevina otkha / ani ohev//(f) ohevet otakh — speaker-form ↔ object-suffix pairings all coherent; coursebook box pairs m→m and f→f exchanges correctly; "Thursday's phase-gate" is right (D41 = Thursday); the D41 seed carries file 05's own showcase sentence.
  - al: ma ata khoshev alai? / be'etzem, anakhnu medabrim alekha! / hen medabrot alayikh — medabrot fpl correct for "they (f)"; alai/alekha/alayikh spelled per file 05, lowercase everywhere (final stress = default; the brief's "aleikha" correctly not used anywhere).
- **C3 historical-present passage.** Zero past-tense forms; every word ≤ D50 and in files 04/05 (spot-derived the full word list — checks out, incl. "me-etmol" for than-comparison via mi-/me- #54, "be-shabat" per D28 precedent, "ma she-" chunk per the D50 worksheet's own footnote). Woman-speaker note kama/medaberet/tzrikha covers exactly the three gendered verbs in the passage. Ten distinct glue words — the box's "6+ glue" instruction still works. The masculine-counting leak ("yom akhad") and English "tutor session" are gone.
- **W4 model.** All model vocabulary ≤ D62 (more/mora, beit sefer, lomed, davar, khadash, akhar kakh, khozer, ha-baita, me'anyen; et before definite ha-avoda), both speaker genders in every frame, present tense only. Worksheet frames match the coursebook's 172-day62 task definition.
- **CAPS audit (SPEC §3.4).** Isolated: baTUakh, KHOdesh(-not-tested-isolated), KOdem kol, be'Etzem, olam (no CAPS in 04) — all correct. Running text: khodesh, shavua, aba, nosea, kodem kol all correctly lowercased. No re-CAPSed running text found in any new content.

**Recorded observations (not defects):**
1. Grid stem/key "lokeakh" is lowercase per 05:T3 and coursebook Appendix B (`210-appendix-b-verbs.html`), while file 04 prints lo**KE**akh. This 04-vs-05 spelling split is a pre-existing course-wide inconsistency; the repair follows the verb-table authority and existing book precedent. No action.
2. D52·C2 key adds an unprompted "(to f) yesh lakh…" variant for an (m)-marked prompt — plan-specified, informative, harmless.
3. The plan's *incidental findings* register is unchanged, as designed: `151-day43.html` still carries la'avod ×3, "toda kam vetaka", lifamim/mitamen spellings; `158-day50.html` warm-up still previews kmo/mistader unfootnoted. Future ticket.

---

## Lens 3 — NO REGRESSIONS

- **(a) checks.py:** `OK — 94 files, no issues` (green).
- **(b) Greps:**
  - "Day 22" tutor-claims: **0** in course md files, `_build/sections/`, workbook sections, and `Hebrew-Course-Manual.html`. Remaining hits are all legitimate or historical: `124-day22.html` day header + `121-day19.html` immersion "Pass 2 comes Day 22" (the two sanctioned non-tutor hits), workbook `204-day22.html` / `902` Day-22 key entries (day numbering), and review-folder audit/plan documents quoting the old text.
  - "be-eize sha'a": **0** in md files, `_build/sections/`, workbook sections, and the manual. Persists ×2 in each of the out-of-bucket interactive-app trio (`index.html`, `_build/app.html`, `The 80-20 Hebrew Method — Interactive.html`), which also still embed the "Day 22" claim — exactly as the plan's incidental-findings register predicted. **Follow-up ticket still open** for the app trio.
  - Past tense in `_build/sections/158-day50.html`: **0** hits for haya/hayiti/kamti/diberti/khashavti (also hitragashti, she-avar).
  - NULs: **0** in all 37 touched files (26 workbook + 6 coursebook + 020-toc + 3 md + manual). The manual's 126-NUL block is gone.
- **(c) Structure/coherence:**
  - Syllabus D34/D39/D50 lines retain their original Focus, "New:" vocab ranges (189–202 / 210–221 / 271–280), Review and Immersion clauses intact around the added drill clauses.
  - D34 reads cleanly: A→B (3-verb grid → 3-cue ladder → im-mini) →C→D→E; key ladder now 3 items matching 3 cues; nothing orphaned.
  - D39: 7-row snap table matches 7-item key; et-mini integrated at B's end; A–E letters sequence.
  - D50: glue bank 8 slots + al-mini inside B; C now 5 items matching the 5-item key; letters sequence.
  - D41: seed line extends the existing small-print seeds; agenda stays open/unkeyed as designed.
  - D64: D items renumbered 1–5 in worksheet and key; B exmeta absorbs the spoken-rep instruction with no dangling prompt; D43's match line renumbers 1–3 cleanly.
