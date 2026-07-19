# Alignment Audit 2 — Vocabulary (workbook vs. course lexicon)

Auditor: 2 of 5 (VOCABULARY). Fresh-eyes verification, no edits made.
Scope: `_build/workbook/sections/*.html` (94 files: 78 day worksheets, part intros, mocks, gauntlet, answer keys, front matter) measured against `04-CORE-VOCABULARY-400.md` (rows 1–385 + personal-lexicon slots 386–400), `02-SYLLABUS-90-DAYS.md` (per-day `New:` ranges), `05-VERB-TABLES.md`.

## Method (scripted, then eye-verified)

- Parsed file 04 into 385 numbered rows with week tags; slots 386–400 handled separately (check 4).
- Extracted every `<span class="tl">` from each worksheet page, normalized (lowercase, stress-CAPS flattened, curly/typographic apostrophes unified, hyphens split so clitics `ha-/be-/la-…` detach).
- **Answer keys do not use `.tl` spans** — answers are plain text under `<p><b>Day N · X</b>…`. Each answer line was attributed to its day and counted as practice for that day (production exercises print an English prompt on the sheet; the Hebrew target lives only in the key — that is still drilling). Without this step, coverage is wildly understated (a naive `.tl`-only scan reports 67 "missing" words; the true number is 19).
- Matching includes file-05 conjugations (all 4 present-tense forms per verb), file-04's sanctioned adjective pattern (tov/tova/tovet/tovim/tovot derivations), and `(f: …)` alternates (e.g. amerika'it, studentit). Multiword phrases count as present when the literal phrase or all content words appear.
- Every surprising script result below was verified by eye against the raw page (greps shown were re-run with alternate spellings: chodesh/temuna/teshuva/amerikai etc. — none found).

Day→week mapping: week = ⌈day/6⌉ (D1–6 = wk1 … D73–78 = wk13); `500-mocks` treated as week 10 (Mock 1 = D59) for gating conservatism; `510-gauntlet` = Day 90.

## 1. Coverage

| Week | Theme | New rows | Drilled in its own week | Ever drilled (whole book) |
|---|---|---|---|---|
| 1 | Survival & pronouns (1–33) | 33 | **100%** | **100%** |
| 2 | Identity, family (34–68) | 35 | 97% | 100% |
| 3 | First verbs, work, place (69–104) | 36 | 97% | 100% |
| 4 | Food & efshar (105–137) | 33 | **100%** | **100%** |
| 5 | Numbers & time (138–172) | 35 | 91% | 91% |
| 6 | City & movement (173–202) | 30 | 93% | 97% |
| 7 | Adjectives & feelings (203–232) | 30 | 87% | 90% |
| 8 | Routine, tech, weather (233–262) | 30 | 97% | 100% |
| 9 | Conversation glue (263–292) | 30 | 90% | 90% |
| 10 | Hobbies & free time (293–320) | 28 | 89% | 93% |
| 11 | Abstract & storytelling (321–348) | 28 | **64%** | **75%** |
| 12 | Work talk (349–375) | 27 | 96% | 100% |
| 12–13 | Repair kit (376–385) | 10 | drilled from D5 as designed | 100% |
| **Total** | | **385** | **356/385 = 92.5%** | **366/385 = 95.1%** |

### The never-drilled list — 19 rows that appear nowhere in the workbook (sheets, keys, mocks, gauntlet, front matter)

| Row | Translit | Week | English |
|---|---|---|---|
| 157 | etmol | 5 | yesterday |
| 159 | KHOdesh | 5 | month |
| 160 | shana | 5 | year |
| 201 | kan | 6 | here (= po) |
| 229 | ra | 7 | bad |
| 230 | atzbani | 7 | annoyed |
| 231 | khakham | 7 | smart |
| 281 | de'a | 9 | opinion |
| 283 | dome | 9 | similar |
| 284 | shone | 9 | different |
| 315 | har | 10 | mountain |
| 316 | tmuna | 10 | picture/photo |
| 321 | olam | 11 | world |
| 323 | siba | 11 | reason |
| 325 | tshuva | 11 | answer (n) |
| 335 | baTUakh | 11 | sure/certain |
| 336 | mitragesh | 11 | excited |
| 337 | mud'ag | 11 | worried |
| 342 | ozer (le-) | 11 | help |

Borderline 20th: **#365 maGIa (arrive)** appears only in the gauntlet sign-off pep line ("ze magia lekha — you've earned it", `510-gauntlet.html`), never in an exercise. Effectively undrilled.

Near-misses verified as genuinely present (matcher initially missed them; confirmed by eye): #313 mekhake (mekhakim word-bank on D56 sheet + "anakhnu mekhakot la-otobus" D56 key), #341 menase / #343 noten (D64 key sentences "menasot", "notnim"), #374 amerika'i (as amerika'it, D70 sheet), #210 me'anyen (as me'anyenet, D39/40 keys), #103 be'emet ("be'emet?" D39 key), #115 of ("ani okhel of kol yom" D19 key), #87 more / #86 student (D15 key word bank "more mora rofe student…").

### Drilled, but never in their tagged week (11 rows)

#53 le- (bare prefix first printed wk7; drilled via sheli/li chain D8–9 — tokenization technicality), #96 al (wk1 via repair phrase; standalone wk7+), #198 EIzo (first wk8), #211 mesha'amem (wk9 only), #256 SEfer (standalone never in wk8; "beit sefer" hits are row 84), #317 miskhak (wk12 only), #328 lemashal, #330 khutz mi-ze (both wk12 only — taught at D61 per syllabus but first printed a week late), #329 zot oMEret (as repair phrase 377 from D5, but never in wk11 as its own entry), #365 maGIa (see above). #384 saper li al… first printed D75 (as sapri li / saper li al, its formal intro being D70) — present but thin.

## 2. Recycling (distinct prior-week rows appearing in each week's sheets + that week's answer keys)

| Week | Prior pool | Recycled | % |
|---|---|---|---|
| 2 | 33 | 23 | 70% |
| 3 | 68 | 45 | 66% |
| 4 | 104 | 57 | 55% |
| 5 | 137 | 64 | 47% |
| 6 | 172 | 66 | 38% |
| 7 | 202 | 95 | 47% |
| 8 | 232 | 64 | 28% |
| 9 | 262 | 78 | 30% |
| 10 | 292 | 70 | 24% |
| 11 | 320 | 77 | 24% |
| 12 | 348 | 96 | 28% |
| 13 | 375 | 12 | 3% |

No recycling desert in weeks 2–12: every week re-touches 60–96 distinct old items in print (percentages fall only because the pool grows). Week 13 (12 items) is the **deliberate taper** — D73–78 are fix-list/monologue/rest pages with almost no printed vocab ("mature cards only — no new", per syllabus), and D74's four monologues + D76's repair-kit cold test recycle from memory, not from print. Not a defect, but worth knowing: printed week-13 exposure is near zero by design.

## 3. Gating (early appearances)

Scripted two ways: (a) first workbook appearance week vs. file-04 week tag — 30 flags; (b) first appearance day vs. syllabus `New:` day — 14 additional same-week/cross-week flags. **Every flag was then eye-checked against the actual page.** Disposition:

- **Footnoted previews on the page (legal)** — verified verbatim notes, e.g.: D1 "sound props from today's sound gym — they become real vocabulary later" (ktzat, LEkhem, mitz, me'od); D1/D2 "ma nishma / yalla / bai ride in today's dialogue — their vocab entries land Day 5", "na'im me'od rides in today's dialogue"; D2/D3 "kafe is previewed as a prop — its vocab entry lands Week 4"; D3 "me'od and rotze are previewed frozen chunks (full entries Days 16 and 13)"; D4 "me'eifo and sham are previewed (full entries Weeks 6 and 3)"; D7 "yesh and gdola are previewed… full entries Days 9 and 10" and "eikh and lo (to him)… full entries Days 11 and 8"; D8 "ha- (the) is previewed inside today's possession chain — its own entry is Week 6. telefon stays a prop (Week 8)" and "ulai (maybe) is previewed — full entry Week 9"; D9 "zman rides in today's chunk ein li zman — full entry Week 5", "be- … lands Day 11", "khaverim (friends, pl.) is previewed"; D10 "aval (but) is previewed — full entry Day 17"; D11 "akhshav and the frozen chunk eize yofi! are previewed — entries Weeks 5–6"; D13 "et before definite objects… full entry Day 17", "mamash is previewed — full entry Week 9"; D31 "previews from Day 34's list — the syllabus drills it today" (nosea); D16 kol yom inside #101's own example chunk.
- **Syllabus-mandated same-day chunks (legal)**: mi-/me- and po on D4 (`New: "ani mi-…", "ani po"`).
- **Repair kit, legal from Week 1** (file 04: "drilled from Week 1"; syllabus D5 = 376–380): efshar / al ("efshar lakhzor al ze?"), khoshev ("rega, ani khoshev"), yoter ("yoter le'at, bevakasha"), zot omeret ("ma zot omeret 'sababa'?"), hevanti. #383 ma da'atkha appears on the D69 tutor agenda, one day before its formal D70 entry — inside the week-1-legal block.
- **Proper names (legal)**: yisra'el, tel aviv, nyu york on D4 (D4 has no footnote for yisra'el, but it is the country name in the syllabus's own "ani mi-___" pattern — benign).
- **Tokenizer homographs — false positives, verified not on page**: "mi" (who, D3) ≠ mi- (from); "ba-bayit" (in-the-house, D14) ≠ ba (come); beit+kafe co-occurrence D14 ≠ "beit kafe" (its true first print is D31, own week); od+lo D5 ≠ "od lo"; "nakhon" D39 is adjective #215 on its own New day, not #382; "aviv" = Tel Aviv; "sefer" via "beit sefer" (#84, its own day).

**Verdict: zero gating violations.** Every genuine early appearance is either footnoted on the page, syllabus-mandated for that very day, repair-kit material, or a proper name. (One course-internal quirk, not a workbook fault: file 04 tags ha- as week 6 while the course itself needs it from D8 — the workbook bridges this correctly with the D8 footnote.)

## 4. Personal lexicon (rows 386–400)

**PASS — learner-filled only, never pre-filled.** D62 (`402-day62.html`) prints the 15-row table (386–400) with empty "My word (English) / Hebrew / translit / Checked / Anki" columns and a slot guide; its only `.tl` content is sentence frames ("ba-avoda sheli ani…", "ha-takhbiv sheli ze…"). D63 is the tutor live-check with blank agenda/debrief lines. Part 4 intro: "you fill the 15 personal-lexicon slots only you can fill." Answer key D62: "your words, verified on Pealim/Morfix… no key." No Hebrew or translit is pre-filled in any slot anywhere in the book.

## 5. The cap (closed lexicon)

Tokenized all translit in the book (`.tl` spans + answer-key text): 684 distinct tokens; 82 not directly in files 04/05. Residue classified by eye, item by item:

- **English instructional meta-text, answer keys only** (~54 tokens: "agenda", "debrief", "model", "circled miss — learner's own", "grid", "ladder", "checklist", "pts", "scored", "session", "morfix"…). Not Hebrew; keys intentionally mix English notes. Worksheet `.tl` spans themselves are clean of English except "ahh" (a D5 dialogue interjection).
- **Proper names** (legal): Dani, David, Maya, Noa, Rina, Sara, Yosi, Tel (Aviv), Nyu York; Scott appears in file 05 itself.
- **Regular derived forms sanctioned by the printed rules** (file 04's adjective pattern; file 05's tables): atzuva, ayefa, gdola, kala, kasha, khadasha, khazaka, khola, ktana, me'anyenet, nekhmada, yafa, zola + file-05 conjugations.
- **Footnoted previews from file 06** (legal per spec): khaverim (D9, footnote quoted above); **yofi** in the frozen chunk "eize yofi!" (D11) — traced to file 06 line 198 ("eize yofi!* — memorize this frozen chunk") and footnoted on the workbook page.
- **Hebrew script**: all 166 `<span class="he">` strings in the letter-track pages exist verbatim in files 04/05 — zero residue.

**Verdict: PASS — zero out-of-cap Hebrew words.** "khaval" (called out by the syllabus as *not* in the list) is confirmed absent. One tooling caveat for future audits: because answer keys aren't `.tl`-wrapped, any span-based cap checker sees only half the book; this audit tokenized the keys separately.

## Overall vocabulary-fidelity verdict

The workbook is a faithful, tightly-gated implementation of the course lexicon: 95.1% of the 385 fixed rows are practiced somewhere, 92.5% inside their tagged week, the closed-lexicon cap holds with zero unauthorized words (every stray token traced to answer-key English, proper names, rule-derived inflections, or two footnoted file-06 chunks), sequencing discipline is genuinely excellent (all 40+ early-appearance flags resolved to footnoted previews, repair-kit items, or syllabus-mandated chunks — not one silent leak), and the personal-lexicon slots are correctly left blank. The one real weakness is **Week 11**: its two vocab-introduction days delegate to "say each aloud 3× from the coursebook list" and drill only the storytelling scaffolds and question verbs, leaving 7 of 28 new rows (olam, siba, tshuva, batuakh, mitragesh, mud'ag, ozer) — plus 12 scattered others, 19 words total (5% of the lexicon) — with zero printed practice anywhere, and words like lemashal/khutz mi-ze first appearing a week late. A learner who does only the workbook (without the Anki deck and coursebook lists the pages point to) would reach the gauntlet never having produced those 19 words on paper; that is a coverage thinness to note for a future revision, not a fidelity failure.
