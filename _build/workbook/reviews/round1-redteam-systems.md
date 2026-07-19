# Round 1 — SYSTEMS REDTEAM (usability walkthrough + integrity audit)

Date: 2026-07-17 · Reviewer: systems redteam (simulated pencil-in-hand customer)
Files audited: all 94 `_build/workbook/sections/*.html` read in full + `checks.py`, `workbook.css`, `TEMPLATES.html` context, SPEC.md, syllabus (02), gauntlet spec (09), vocab (04), README (00), prior review (round1-pedagogy.md).
Method: programmatic header extraction (dnum/dmeta/day-focus, all 78 days) checked against the syllabus line by line; per-exercise inventory script (items/blanks/rowlines/tallies) cross-checked against key answer counts on 22 sampled days across all 4 parts; `checks.py` run (result: "OK — 94 files, no issues") and its coverage limits mapped; coursebook duplication spot-check on D1/D25/D34/D50/D68 (`_build/sections/101,127,136,158,178`); Appendix-A pointer verified against coursebook TOC; CSS blank widths measured; hygiene greps (TODO/placeholder/entities/double-spaces/comments/inline styles).

Mapping audit result up front: **all 78 day headers pass** — day numbers, weekdays ((N−1) mod 6), week labels (ceil(N/6)), phase chips, day-type (S/T/F/M/P/taper), and tutor numbering #1–#22 on exactly the syllabus's 22 tutor days all match. Mock sheets (500) and gauntlet sheet (510) match file 09 verbatim (segments, rubric wording, targets, lifeline caps). Friday totals: D6–D54 all sum A5+B5+C5+D5 = /20 with the SPEC scoring band; D60 mini-test sums 4+3+3 = /10; D66 sums 5+5 = /10; D72 has none with an explicit "the mock WAS the test" line — all per SPEC convention.

---

## SECTION A — Adjudication of round1-pedagogy OPEN items

| Item | Ruling | Evidence in current files |
|---|---|---|
| P1.1 (adjudicated — verify only) | CONVENTION HELD | Spot-checks: CAPS only in isolated positions (banks `be'Etzem · ke'Ilu` 408 E; `MAshehu · af PA'am` 310 B; single-word key answers `mitkaLEakh` 903 D44) ; running sentences lowercase throughout keys (`ani nosea la-kenyon…` 902 D31). No re-CAPS of running text found. |
| P1.2 patch-day pointer | **CONFIRMED-STANDS** | 500-mocks.html debrief list still ends "They headline the next week's patch day"; 318-day60.html post-mortem prompt still "…they headline next week's patch day"; Weeks 11–12 have no patch day; no "Mock fix #_" seed lines exist in the A-blocks of 401/404/407/408. (D66 and D72 route correctly — "this week's drills" / "Tutor #21's fix list (Day 73)" — the break is only 500 + 318.) |
| P1.3 D64 pencil budget | **CONFIRMED-STANDS** | 404-day64.html B is still a 10×2 grid = 20 *written* questions, plus C 4-form grid (15 blank cells), D 6 translations, A 5, E 2 rowlines. No trim, no write-one/say-one split. |
| P1.4 D41 kit item "efshar lakhzor al ze?" | **ALREADY-RESOLVED** (at course level) | 223-day41 A cold-check lists exactly phrases 376–380, and syllabus D5 explicitly teaches "phrases 376–380 (recognition + rote)"; file 04 tags the kit "drilled from Week 1." So the list *is* "the D5 five" in course terms — legal. Residual drift logged as new finding S3-1 (the workbook's own D5 page drills a different five). |
| P1.5 scored script items lack keys | **CONFIRMED-STANDS** (Part 1 only) | 901 has no key lines for the script rows on 111 (5 read-words), 113/114/115/116/117 (5 each), or 118's 10-word cold read — which is *scored* (D item 4, 1 pt). Only 113 points at "Appendix A of the coursebook" (verified: Appendix A exists). Parts 2–3 read-it lines ARE keyed inside D entries (e.g. 902 D25 "read it: shalosh · SHEva · Eser"; 903 D44) — so the fix is Part-1-scoped: add key lines (or the Appendix-A pointer) for 111/113–117 rows and 118's cold read. |
| P1.6 D25 phone numbers need "efes" | **CONFIRMED-STANDS** | 207-day25 E still: "Say your phone number aloud in Hebrew, digit by digit … then write it in words." File 04 contains no zero anywhere in the 400; no footnote preview. Unanswerable for any number containing 0 (i.e., nearly all). |
| P2.1 Part-3 warm-up SRS | **CONFIRMED-STANDS** (partially mitigated) | 302 A4 and 310 A4–A5 reach back to W2–W5, but 304 has only A4 (od kafe), 308 leans W9 in 4 of 5 items, 314 items 1–4 are all D55/56 material. The "swap 2 items per sheet for W1–5" was not done on 304/308/314. |
| P2.2 D30 same-morning words scored | **ALREADY-RESOLVED** | 212-day30 day-focus now reads "…new words 168–172 land this morning and are in the test." |
| P2.3 kit v1→v2 box on D70 | **CONFIRMED-STANDS** | 410-day70 D is the cold test ("tick against vocab 376–385") but no note explains the v1→v2 upgrade; no box added. |
| P2.4 Friday scoring drift in howto | **CONFIRMED-STANDS** | 030-howto Friday row still says only "Score it /20 honestly." No mock-week /10 line. (Mitigated at point of use: D60/D66 scoreboxes say "/10 … the gate is the mock score.") |
| P2.5 breakdown-log home | **CONFIRMED-STANDS** | 040-tracker "Breakdown collection" is still 12 rowlines for 13 weeks; no tutor-day debrief foot says "copy tonight's breakdowns to the tracker ledger" (checked all 22 tutor sheets); 316-day58 still says "pull your breakdown logs (Days 43–57)" without naming where they live. |
| P2.6 D19 12-today/8-tomorrow cap | **CONFIRMED-STANDS** | 201-day19 uses ~13 of the 20 new food nouns (mayim, kafe, te, khalav, lekhem, basar, of, dag, yerakot, perot, salat, mitz, uga) with no split marking or preview footnote. |
| P2.7 format fatigue W5–7 | **CONFIRMED-STANDS** | C is "Translate" on every standard day 207–222 (207, 209, 210, 213, 215, 216, 219, 221, 222); D varies only twice (203 D21 match, 215 D33 match). No m↔f transform or timed-snap C variant added. |
| P2.8 D31 nosa'at/nos'im early | **CONFIRMED-STANDS** (partially mitigated) | 213-day31 B gained the footnote "*nosea … all 4 forms come Wednesday," but B4 (`hi ___ (travels)` → nosa'at) and B5 (`anakhnu ___` → nos'im) still demand *written* f/pl forms printed nowhere on the page (902 key confirms nosa'at/nos'im expected). Neither prescribed fix (print 4 forms in B header, or own-form-only) was applied. |
| P2.9 D61 pre-session load (+trim D28/D68) | **PARTIALLY-RESOLVED** | 401-day61 now matches the prescribed shape exactly: "Say each new word aloud 3× from the coursebook list" + 4 scaffold lines + mekave grid (3 blanks). But D28 (210) B and D68 (408) B still carry 8 items each — no evident trim. |

Adjudication tally: **11 CONFIRMED-STANDS · 2 ALREADY-RESOLVED · 1 PARTIALLY-RESOLVED** (P1.1 verify-only: passed).

---

## SECTION B — NEW FINDINGS

### SEV1 — book unusable/wrong at that point
None found. (The one unanswerable scored-adjacent task — D25 phone numbers — and the one dangling flow pointer — "next week's patch day" — are pedagogy P1.6/P1.2, adjudicated above as still standing.)

### SEV2 — friction
1. `318-day60.html` · Week scorecard · says "Tutor ×3 + mock" with 4 checkboxes, but Week 10 has only 2 tutor sessions (#15, #16) + Mock #1 — learner can never tick 4 and will think they missed a session; every other week's scorecard counts correctly (D48/D54 ×3; D66/D72 list #17/#18, #19/#20 by name) · fix: relabel "Tutor #15 □ Tutor #16 □ Mock #1 □".
2. `406-day66.html` · self-test B1–B2 · "All 4 forms of mesaper/makir" (1 pt each) must be written into a single `.blank.wide` = 130 pt ≈ 4.6 cm; the answer is ~35 handwritten characters · fix: four short blanks or `.blank.full` per item.
3. `040-tracker.html` · Recordings log · no rows for the three mock recordings (D59/65/71) even though 406 and 412 scorecards require "Mock recording sent to your partner" — the send has no logging home · fix: add 3 rows or a one-line note "mock recordings: logged on their score sheets".
4. `902-answers-p2.html` · Day 20 · two contradictory entries back-to-back: "**Day 20 · A–C** open — … No key." immediately followed by "**Day 20 · A** model agenda: …" · fix: merge into one entry ("A model below; B–C open").
5. `checks.py` · answer-pairing check · the guarantee "every closed A–D has a key" is satisfied on tutor days by invisible HTML comments (`<!-- Day 43 · C -->`) in 902/903/904, so a genuinely missing key on any future closed B–D exercise in a tutor-shaped file passes silently; also the docstring advertises `[--strict]` but the flag is never parsed · fix: teach the checker an explicit "open" marker instead of comments; implement or remove --strict. Script-row items (exlet א) and ✓-blocks are invisible to it entirely — exactly where P1.5 lives.
6. `020-toc.html` · whole file · prints "generated in final pass" if the final pass slips; every "back of the book" pointer in the body (030, 317, 400, 405, 411, 417, 418) is page-numberless until then · fix: keep on the Round-3 gate checklist; fail the build if the placeholder string survives.

### SEV3 — polish
1. `105-day05.html` · B/C vs later kit pages · the workbook's D5 "repair kit" = od pa'am + lo hevanti + yoter le'at + ma zot omeret + rega ani khoshev, but every later cold test (223 D41, 410 D70, 416 D76) uses the canonical 376–380 set (efshar lakhzor al ze? + eikh omrim ___ be'ivrit? in place of od pa'am + lo hevanti) — "efshar lakhzor al ze?" is never once written/drilled in the workbook before its D41 cold-check · fix: add it to 105 B or footnote it there.
2. `216-day34.html` · B ladder item 1 · "le'an ata holekh? (the sea) → ani holekh la-yam" is verbatim the coursebook D34 T1 example #1 (`_build/sections/136-day34.html`) · fix: swap destination (la-khof). Duplication spot-check otherwise clean on D1/D25/D50/D68 — workbook complements (written mode, fresh items) as required.
3. `903-answers-p3.html` · line "**Day 58 · Day 59**" · label formatted like a day-letter reference, reads as "Day 58 · D…" · fix: "Days 58–59".
4. `904-answers-p4.html` · Day 61 · the real key content (mekave grid: "mekava, mekavim, mekavot") is appended to an entry that begins "open — … No key," where nobody will look for it · fix: give the pre-learn grid its own labeled line.
5. `030-howto.html` · "א (script minute) … weeks 1–3" · read-it lines actually continue through Week 10 (D25–D56 D-blocks, 302/308 "Read it") with no framing that week-5+ read lines exist and are optional · fix: one clause in that table row.
6. `workbook.css` · `.dayfoot` has no keep-with-previous/break protection; on 2-page days (e.g. 216, 404) the foot can orphan onto a page alone; `.selftest` has no break rule and will split its 2 px border across pages · fix: verify in PDF QA round; add `break-inside` guards if WeasyPrint misbehaves.
7. `406-day66.html` · self-test B "1 pt each" where one "item" = 4 verb forms · partial-credit ambiguity (3 of 4 right = ?) · fix: "all 4 right = 1 pt".
8. `010-copyright.html` · `style="line-height:1.7"` · only inline style beyond trivial margins book-wide (SPEC §7 nit) · fix: class or leave.
9. OUT-OF-SCOPE OBSERVATION for the coursebook team: coursebook `158-day50.html` sample monologue is in past tense (haya, kamti, hitragashti, diberti…), violating the course's present-tense-only rule; the workbook's own 308 E ("Present tense only") actively contradicts it. No workbook change needed.

File hygiene sweep: no TODO/TKTK/placeholder text (except 020 by design), no NULs, no unclosed entities, no double-spaces in visible text, HTML comments only in the three answer-key files (non-printing; see SEV2-5).

---

## Counts
- SEV1: 0 · SEV2: 6 · SEV3: 8 (+1 out-of-scope observation)
- Adjudication: 11 stands · 2 resolved · 1 partial (of 14 P1/P2 items)

## Top 3 systemic patterns
1. **The mock→patch pipeline breaks after Week 10.** The debrief protocol's last step ("headline next week's patch day", 500 + 318) points at a page that exists only once (D58); Weeks 11–12 have no receiving slot for mock fixes. Everything else in the chain (D57→59, D62→63, D72→73, D77→78) resolves cleanly — this is the book's one genuine dangling pointer.
2. **Non-A–D exercise types sit outside the QA net.** Script rows (א), ✓-blocks, and pre-learn boxes aren't seen by checks.py's letter-based key pairing; that's precisely where the missing keys (P1.5), the comment-workaround (SEV2-5), and the buried mekave key (SEV3-4) all cluster. Extend the checker's vocabulary, and this whole class disappears.
3. **Calibration drifts at the edges of the template.** Where an exercise deviates from "one word per blank / one week per warm-up" the fit degrades: 4 forms into one wide blank (D66), full sentences on wide blanks (D34/D28 family), same-week-heavy Part-3 warm-ups (P2.1), C-slot monotony in W5–7 (P2.7). The template is excellent; its exceptions need hand-fitting.

## Files CLEAN (no adjudicated-open item and no new finding)
000, 010*, 100, 200, 300, 400, 510, 900, 901*(P1.5 fix lands here), and day files: 101–104, 106–112, 113–118*(118 via P1.5), 202, 203, 204, 205, 206, 208, 209†, 210†, 211, 212, 214, 215†, 217, 219†, 220, 221†, 222†, 224, 301, 303, 305, 306, 307, 309, 311, 312, 313, 315, 317, 402, 403, 405, 409, 411, 412, 413, 414, 415, 417, 418.
\* = touched only by a fix landing elsewhere · † = clean individually; part of the P2.7 rotation family.
Files carrying findings: 020, 030, 040, 105, 201, 207, 213, 216, 302/304/308/310/314 (P2.1), 316, 318, 401/404/407/408 (P1.2 seeds; 404 also P1.3), 406, 410, 500, 902, 903, 904, checks.py.
