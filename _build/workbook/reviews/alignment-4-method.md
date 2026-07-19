# Alignment Audit 4 — Method & System Fidelity

Auditor 4 of 5 · Fresh-eyes review, no edits made.
Scope: does the workbook (`_build/workbook/sections/*.html`) implement the course's SYSTEM — the 60-minute day, the weekly rhythm, the T1–T4 drill templates, the SRS rules (file 07), the script policy (file 03), the mock/gauntlet machinery (file 09), the stakes and tools (file 10, README), and the immersion boundaries (file 08)?

Coverage: all 83 workbook section files head-mapped (day label, weekday, exercise structure); 40 read in full (Days 1, 5, 6, 10, 18, 19, 20, 21, 24, 25, 28, 42, 43, 44, 46, 48, 50, 52, 54, 56, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, plus howto, tracker, part dividers, mocks, gauntlet, answer-key intro, cover, copyright, TOC). Coursebook letter schedule spot-checked in `_build/sections/` (Days 1–5, 7, 10).

---

## 1. The 60-minute contract

**Ground truth (README):** one 60-min block — 0–10 Anki · 10–20 script/listening · 20–40 new material + drill · 40–55 output (tutor days replace drill+output) · 55–60 log. Master plan §4 row 6: 60-min hard budget is a named design decision. The workbook claims (howto, copyright page): "10–15 minutes of writing, all of it inside the hour… never extra homework," with an explicit block map (A–D → drill block; E → production block; א → script side-channel; self-test → integration session; tutor sheet → agenda/debrief slots).

**Sampled sheets — honest pencil-minute estimates** (writing + the say-first reps that are anyway the day's drill are not double-counted; estimate is pencil time only):

| Day | Type | Items to write | Est. pencil-min | Verdict |
|---|---|---|---|---|
| D1 | P1 standard | ~26 short items + 2 lines | 9–11 | FITS |
| D5 | P1 repair kit | ~21 items + 2 lines | 10–12 | FITS |
| D10 | P1 standard + script row | ~21 items + trace boxes | 10–13 | FITS |
| D18 | Friday phase gate | 15 test items + 10 script reads + checklists + booking | 13–16 | TIGHT |
| D19 | P2 standard (T1) | ~27 items | 12–15 | FITS/TIGHT |
| D20 | Tutor sheet | 6 agenda lines + 3-row debrief grid | 8–10, slotted exactly into the syllabus's 5-min agenda + 10-min debrief | FITS |
| D24 | Friday self-test | 15 items + 3-row breakdown grid | 12–14 | FITS |
| D28 | P2 standard (T2) | ~25 items + 3 lines | 13–15 | TIGHT |
| D44 | P3 standard | ~26 items | 12–14 | FITS |
| D58 | Patch day | 10 grid cells (+×10 aloud = the drill block itself) | 6–8 | FITS |
| D62 | Lexicon build | 30 table cells + 15 dictionary verifications + 3 sentences (+15 Anki cards "tonight") | 15–20 | TIGHT (heaviest sheet; but the syllabus gives this day exactly this focus) |
| D64 | P4 standard (T2) | ~31 items incl. 10 written questions | 15–17 | TIGHT |
| D68 | P4 standard (T3) | ~24 items + glue ticks | 14–16 | TIGHT |
| D77 | Taper | 2 blanks + ticks | 2–3 | FITS |

No sampled sheet BLOWS the hour. The distribution: Part 1 sheets comfortably fit; the densest sheets (D62, D64, D18, D68) run to the top of — or 2–5 min past — the "10–15 pencil-min" claim, but each one's overage is work the syllabus itself assigns that day (D62's 15-word verification, D64's 20-question drill, D18's gate checks), so the pencil is riding the day's existing blocks, not adding a new one.

**Work with no slot in the hour:** three sheets say "into Anki **tonight**" (D60, D62, D72) and D62 says "All 15 Anki cards written tonight" — strictly outside the 60 minutes. However, the course itself puts deck maintenance at the day's edges (file 07: add each week's words "on its Sunday **(or the night before)**"; file 09's debrief protocol is its own 30-min block "same day or next morning" and includes "add all 5 to Anki"). So the workbook is copying a course norm, not inventing homework. The mock-day debriefs occupy days whose syllabus entry IS the debrief (D60/66/72), so they have a slot.

**Verdict: ALIGNED.** The 60-min contract is respected by design (block mapping is explicit and correct); ~4 sheets are TIGHT at the 15-minute ceiling, none blow the hour, and the only out-of-hour asks are minutes of Anki card-entry that files 07/09 themselves schedule outside the block.

---

## 2. Weekly rhythm & Shabbat

**Ground truth (README/02):** Sun–Fri study, Friday before sundown, no study Friday sundown → Saturday night, holiday = slide (buffer in weeks 12–13).

**Evidence:**
- All 78 day sheets carry weekday labels, verified programmatically: every week runs Sunday→Friday, no Saturday appears anywhere as a study day.
- All 13 Fridays (D6, 12, 18, 24, 30, 36, 42, 48, 54, 60, 66, 72, 78) are labeled "Friday · before sundown."
- Course "before sundown / before Shabbat" notes are reproduced where the course has them: D6 "Sent to partner before Shabbat," D24/D30/D36/D42 "sent … before Shabbat," D66 mock recording before Shabbat, D78 "20 minutes, light, before sundown — then stop" + gauntlet-eve checklist "confirm calmly, before Shabbat."
- Progress tracker habit grid has Sun–Fri columns only, with the caption "Shabbat is blank on purpose."
- Saturday appears only as *content* (translation items like "We (f) never watch TV on Shabbat," D28's "tomorrow is Shabbat!") — cultural material, not tasks.
- Holiday-slide: not contradicted anywhere. D78 is kept as the buffer day; D72's decision box carries the mock-slide rule; the workbook correctly leaves the hebcal/holiday mechanics to the coursebook (workbook howto points all scheduling to the coursebook).

**Nit (wording only):** the Sunday warm-up line "yesterday's circled miss" and D6's "those get tomorrow's trace boxes" read literally across the Shabbat gap (yesterday-from-Sunday = Saturday). It is obviously "previous/next study day" and creates no actual Saturday task, but a literal reader could notice.

**Verdict: ALIGNED.** No workbook task implies Saturday work; Friday sundown framing is complete and consistent.

---

## 3. T1–T4 template fidelity (weeks 4–13)

**Ground truth (file 06, end):** T1 substitution ladder (swap one slot through 8–10 items, then swap the pronoun, end with TRUE sentences) · T2 role-play both sides (greeting → 3 exchanges → a built-in misunderstanding → closing; both roles, twice) · T3 timed monologue (2–3 min, record → listen → note 3 gaps → look up only those → re-record) · T4 shadow (60–90 sec audio, sentence-repeat then speak WITH it). File 02 assigns a specific template to every non-tutor day from Week 4.

**Checked: all 33 week-4+ non-tutor days** against the syllabus assignment. Result table (syllabus assignment → workbook instantiation):

| Day | Syllabus | Workbook | Match |
|---|---|---|---|
| D19 | T1 "ani rotze/ohev X" | B: "T1 ladder" — 4-form grid + 6 food-slot frames + "Lap 2 … every pronoun swapped" + TRUE-sentence E | YES |
| D21 | T2 café role-play | B: "T2 café role-play" — scripted scene incl. **deliberate misunderstanding** ("(too fast, mumbling)" → repair line) + Lap 2 with roles/genders swapped | YES (exemplary) |
| D22 | T1 "ba-boker ani shote kafe" | B: "ose + T1 time ladder" | YES |
| D24 (F) | T3 "yom shel okhel" 2-min | "T3 scaffold" box: record → listen once → 3 gaps → re-record ("the re-record is the one you send") | YES |
| D25 | T1 numbers | B: "T1 number ladder" (feminine counting forms) | YES |
| D27 | T1 clock | B: "T1 clock ladder" | YES |
| D28 | T2 self-Q&A days-of-week | B: "T2 self-interview" — write questions, answer aloud both laps | YES |
| D30 (F) | T3 narrate day 2-min | Checkpoint: record daily-schedule monologue, re-record sent | YES |
| D31 | T1 places | B: "T1 ladder" | YES |
| D33 | T2 lost tourist | B: "T2 lost tourist" — with built-in "(fast, mumbled)" repair moment | YES |
| D34 | T1 movement verbs | B: "movement verbs + T1 ladder" | YES |
| D36 (F) | T3 3-min city | "T3 scaffold · my city and my day (3 min, recorded)" | YES |
| D37 | T1 feelings | B: "margish + T1 feelings ladder" | YES |
| D39 | T1 agreement snap | B: "T1 agreement snap" | YES |
| D40 | T2 react to statements | B: "T2 reaction drill" (bank of reactions, say with feeling) | YES |
| D42 (F) | T3 "ma ani ohev ve-lama" | "T3 scaffold" box with record→gaps→re-record | YES |
| D44 | T1 full-day narration | B: "the full-day ladder" (unlabeled but T1-shaped) + E 60-sec narration | YES |
| D46 | T2 phone self-interview | E: "self-interview, out loud" (B is a form grid) | YES |
| D48 (F) | T3 "ha-shavua sheli" | Production: 3-min monologue + gaps + re-record | YES |
| D50 | "T4 — re-record D48's monologue with glue" (syllabus's own wording) | E: "T4: re-record Friday's monologue with 6+ glue words" | YES (mirrors the syllabus; see note below) |
| D52 | T1 "yesh mashehu she-…" | E: "T1: yesh mashehu she-… about your real life" | YES |
| D54 (F) | T3 opinion piece | Production + checkpoint: record polished 2-min opinion | YES |
| D56 | T2 fake weekend + invite | E: "T2: plan a fake weekend aloud, both roles — invite an imaginary friend" | YES |
| D58 | patch: 5 weakest in T1 format ×10 | Patch grid + "T1 the stubborn ones: swap the pronoun and run the ladder again" | YES |
| D60 (F) | worst 5 → T1 drills | Post-mortem grid ×10 + Anki | YES |
| D62 | **T3 "ma ani ose ba-avoda" v1** + lexicon build | Lexicon table + "Put 3 of them in your mouth" (3 sentences). **No T3 monologue slot on the sheet.** | **NO — only miss found** |
| D64 | T2 20 questions at a photo, 3 min | B writes 10 + says 10 more; E: "Fire 20 questions at them aloud," 3 minutes | YES |
| D68 | T3 "ha-avoda sheli" v2, 3 min | E: "T3 · 'ha-avoda sheli' v2 — 3 minutes, timer visible, recorded" + gap lines feeding tomorrow's warm-up | YES |
| D70 | T4 shadow 2 min | E: "T4 shadow · 2 minutes of native audio, then speak WITH it" | YES |
| D72 (F) | transcribe 3 worst exchanges | "Transcription post-mortem" 3-row grid ×10 | YES |
| D74 | T3 four monologues back to back | Lap log: 4 monologues, timed, recorded, Week-10 comparison | YES |
| D76 | repair-kit cold + weakest 3 | Exactly that | YES |
| D77 | one gentle intro lap | Exactly that | YES |

**Findings:**
- 32/33 template days instantiate the RIGHT template. The T2 sheets are notably faithful — they build in the template's required "misunderstanding on purpose" (D21, D33) and both-roles-twice laps, which would have been easy to drop on paper.
- **One drift — D62:** the syllabus assigns "T3 — 'ma ani ose ba-avoda,' v1" alongside the lexicon build; the worksheet has no monologue slot (only 3 sentences). D68 then calls itself "v2," so the versioning chain assumes a v1 that the workbook never scaffolds. The coursebook presumably still assigns it; on the workbook's own terms this is a dropped instantiation, defensible only as a page-budget choice on the book's densest sheet.
- **Inherited course quirk, handled correctly:** file 06 defines T4 as *shadowing*, but syllabus D50 labels a re-record-with-glue drill "T4." The workbook reproduces the syllabus's label rather than "correcting" it — the right call for fidelity, but the label mismatch originates in the course, not the workbook.

**Verdict: ALIGNED** — with one specific drift (D62's missing T3 v1 scaffold).

---

## 4. SRS alignment (file 07)

Rule-by-rule mapping, file 07 → workbook mechanism:

| File 07 rule (quoted) | Workbook counterpart | Status |
|---|---|---|
| "Build ONE Anki deck … adding each week's words on its Sunday (or the night before)" | No workbook mechanism (deck-building stays in coursebook/07). Daily "Anki" tick in every dayfoot + "Anki every day" 6-box row on every Friday scorecard confirm the habit without duplicating the instruction. | Consistent (division of labor per howto: "One book teaches, one book drills") |
| "You must SAY it aloud before flipping. Typing is banned (80/20: we don't train writing)." | Workbook's pencil rule 1: "Say it aloud before you write it. Every item." Writing is transliteration-only, framed as "evidence, not the event." No typing anywhere. | ALIGNED (same speak-first ethic; pencil ≠ the banned typing-during-review) |
| Settings: "New cards/day: 8 (Weeks 1–3: 12)… Maximum reviews… Learning steps… Leech threshold: 4 lapses → … your **breakdown list** and become that week's **T1 drill fodder**" | Settings themselves: correctly absent (coursebook's job). Leech→drill pipeline: **implemented** — D58 patch list pulls "your tutor-day debrief grids + the tracker's breakdown ledger **plus Anki lapses**: the 5 patterns that keep biting," drilled in T1 format. Tracker's Breakdown ledger is the paper breakdown list. | ALIGNED |
| Manual schedule "X+1, X+3, X+7, X+16, X+35. Keep a paper grid" (for Anki refusers) | No paper SRS grid in the workbook — the natural home for it, if anywhere. The daily A warm-up covers X+1 only. | GAP (no counterpart; not a contradiction — the workbook assumes Anki, as the course prefers) |
| 3-touch rule: "**Same day:** 3 different sentences of your own making" | E "Say it, then write it" — TRUE-sentence production every standard day (speak first, standing; typically 2–3 written of more said) | ALIGNED (slightly under 3 *written*, but the 3 spoken are the drill block's) |
| "**Next day:** used in 1 sentence during your drill block, from memory" | A "Warm-up recall — yesterday + before · say it aloud, then write it" on every standard day: 5 sentence items recalling the previous day's material + the circled-miss line | ALIGNED (this is the warm-up's exact function; it recycles, it does not re-teach what Anki owns — items are sentence-level production, not card-flips) |
| "**That Friday:** appear at least once in your weekly recording. Scan the week's list before recording" | Friday production checklists enforce it concretely: D42 "Used 5+ of this week's adjectives" · D54 "Used ≥5 glue words … ani khoshev she- ≥3 times" · D18 monologue beat list | ALIGNED |
| Weekly self-check item 1: "Anki retention this week ≥85%? … Below → cut new cards to 5/day" | **No workbook counterpart** — no retention line on any Friday sheet ("85"/"retention" appear nowhere). | GAP (flag: the Friday self-test page had a natural slot for this one-line check) |
| Weekly self-check item 2: "Speak your four core monologues' CURRENT versions" | Partial: each Friday re-records ONE current monologue; all four together only at D74. (The syllabus's own Fridays also don't run all four — the gap is inherited from 02 vs 07.) | PARTIAL (inherited) |
| Weekly self-check item 3: "Read 10 random Hebrew-script words … cold. (Weeks 3+)" | D18 script row: 10-word cold read ("Ten for ten closes Phase 1's script channel"); thereafter weekday "Read it" lines (2–3 words) through Week 10, not a Friday 10-word read | PARTIAL |
| Weekly self-check item 4: "Repair-kit cold test … instant" | D6 + D18 production items; D70 written cold test; D76 cold pass. Not on every Friday. | PARTIAL |
| Weekly self-check item 5: "Update the breakdown list; pick the top 3 for next week" | Friday breakdown grids (D24 etc.), "Breakdowns fixed" tallies, tracker ledger, D58/D60/D66/D72 fix pipelines | ALIGNED (strong) |
| Recycling rule: "Nothing is ever 'done.' Each phase's monologues get re-recorded in the next phase with the new machinery" | Implemented and even instrumented: D50 re-records D48's monologue with glue; D68 is explicitly "v2 … this time glued"; D74 lap log compares against Week-10 times; the four monologues named on D74 match file 07's four exactly | ALIGNED (exemplary) |

**Workbook mechanisms file 07 does NOT sanction** (checked for contradiction):
- The **/20 Friday self-test** and /10 mock-week mini-tests — an invention, but explicitly subordinated on every scorebox: "diagnostic — the course gates stay the recordings and mocks." No gate-conflict. Sanctioned-adjacent, harmless.
- **Circled-miss → tomorrow's warm-up** — an invention consistent with the breakdown-list ethos; feeds the A slot that file 07's touch-2 requires anyway.
- **"Missed twice → … your Anki deck"** (howto) and D63's "every fix goes back into the deck tonight" — file 07 only loads the deck from file 04, but file 09's debrief ("add all 5 to Anki") establishes the same pattern; extension in the course's own spirit.
- Nothing in the workbook **double-drills what Anki owns**: no word-list flip drills, no card duplication on paper; A/C items are sentence-production, which is the 3-touch rule's territory, not Anki's.

**Verdict: ALIGNED** — every load-bearing file-07 rule that belongs on paper has a workbook mechanism; the flagged absences are the ≥85% retention check (the one real hole), the every-Friday four-monologue lap, and the paper grid for Anki refusers. No contradictions.

---

## 5. Script policy (file 03)

**Ground truth:** read print letters only, 10 min/day weeks 1–3, recognition only; no handwriting, no cursive, no nikud mastery; translit primary through W4; W5–7 Hebrew + translit side by side; W8+ script first, translit only for new words. Syllabus letter schedule: W1 = א ב ג ד ה ו ז ח ט י כ ל; W2 = מ נ ס ע פ צ ק ר ש ת + finals; W3 = read own vocab.

**Evidence:**
- **Letter schedule vs coursebook — exact match.** Coursebook (spot-checked in `_build/sections/`): D1 no script block; D2 א ב ג; D3 ד ה ו; D4 ז ח ט; D5 י כ ל "completing the 12-letter Week-1 set"; D7 מ נ ס; D10 ת + the five finals. Workbook script minutes: D1 none; D2 א ב ג; D3 ד ה ו; D4 ז ח ט; D5 י כ ל ("Week-1 letters complete: א ב ג ד ה ו ז ח ט י כ ל"); D6 review on sight; D7 מ נ ס; D8 ע פ צ; D9 ק ר ש; D10 ת + finals matching ("complete Week 2"); D11 "all 27 shapes done"; D12 sight review; D13–17 read-own-vocab (Week-3 style per the syllabus); D18 ten-word cold read = file 07's self-check item. Day-for-day identical to the coursebook and consistent with 02's week sets.
- **Recognition-only framing:** every script minute is captioned "optional recognition booster — trace, say the sound, move on." The howto slots it "inside the 10-minute script side-channel" and rule 2 states "Hebrew script stays a recognition skill… Nobody grades your handwriting on Day 90 — or ever."
- **Tracing vs the handwriting exclusion:** the course excludes handwriting as a *trained skill* (cursive: zero; "writing/typing fluency" excluded). The workbook's trace rows are 3 boxes per letter, explicitly optional, framed as shape-locking for recognition, and are never tested or graded; production exercises never require Hebrew script (translit throughout, "translit is fine" on every translate block). Defensible as recognition support; it stays a booster, not a channel.
- **Week distribution of the reading apparatus:** W1–3 script minutes (side-channel) → W4 no Hebrew at all on the sheets (translit primary through W4 ✓) → W5–7 "Read it (recognition only)" lines of 2–3 words on ~3 sheets/week (D25/27/28, D31/33/34, D37/39/40) → W8–10 "Read it — script first from this week" (D44/46, D50/52, D56), matching file 03's "Week 8+: Hebrew script first" for that week's vocab. After W10 the read-it lines stop (mock-prep weeks); the howto states this openly ("keep appearing through Week 10, still optional"). Vocab *presentation* policy (Hebrew+translit side by side W5–7, script-first W8+) is the coursebook's job and is not contradicted here.
- No nikud anywhere; no cursive anywhere (course excludes both).

**Verdict: ALIGNED.** Letter schedule matches the coursebook exactly; tracing is defensibly framed as optional recognition support; the translit-primary → read-it progression tracks file 03's phases.

---

## 6. Mock/gauntlet system (file 09)

**Evidence — formats/targets/lifelines (workbook score sheets + day sheets vs file 09):**

| Item | File 09 | Workbook | Match |
|---|---|---|---|
| Mock #1 | Week 10 D59, 8 min, regular tutor warm, segments 1–3, index card 5 keywords, no English, lifelines unlimited but counted, target ≥10/20 | D59 checklist + Mock #1 sheet: all identical, incl. "5 keywords, NOT sentences" and "unlimited today but every one is counted" | EXACT |
| Mock #1 decision | "Below 10 → add a 4th weekly tutor session in Week 11; the plan continues" | D60 scorebox: "≥10 advance clean · below 10: book a 4th tutor session for Week 11 — the plan continues either way" | EXACT |
| Mock #2 | Week 11 D65, 12 min, tutor neutral not helpful, normal speed unless asked in Hebrew, segments 1–4, no aids, max 5 lifelines, ≥12/20 and ≥2 on Range | D65 checklist + Mock #2 sheet: all identical | EXACT |
| Mock #2 decision | "Below → Week 12's tutor sessions all become surprise-topic gyms" | D66: "Below either → every Week 12 tutor session becomes a surprise-topic gym (Day 69 shows the shape)" | EXACT (gate correctly applied to BOTH the 12 and the Range ≥2) |
| Mock #3 | Week 12 D71, full 15 min, all 5 segments, never-spoken-to native via one-off iTalki community tutor, exact Day-90 conditions, real rubric | D71 checklist + Mock #3 sheet: all identical, incl. "max 3 lifelines — exactly like Day 90" | EXACT |
| Mock #3 decision | "≥14 → taper. 12–13 → pass is live; Week 13 attacks the two weakest categories. <12 → invoke the one-time slide: move the gauntlet one week, convert Week 13 to a second Week 12. The stakes stay armed either way" | D71 note, D72 decision box, and Mock #3 sheet: verbatim thresholds and consequences, plus "tell your referee today" | EXACT |
| Rubric | 5 categories × 1–4, all 20 cell descriptors | Reproduced verbatim on all four sheets | EXACT |
| Gauntlet pass | "Pass = 14/20, no category at 1, ≤3 'eikh omrim' lifelines" + counts (English words, lifelines, repetitions) | Gauntlet sheet scorebox: "PASS = ≥14/20 · no category at 1 ☐ · lifelines ≤3 ☐" + all three tallies | EXACT |
| Gauntlet format | 5-segment table, partner instructions verbatim, ≥4 learner questions, >10-sec silence rule | Reproduced verbatim, incl. "send this page in advance" | EXACT |
| Day 90 morning / afterwards | No studying; one intro lap, song, shower, water; post the video, score honestly, celebrate | "The morning of" and "Afterwards" boxes: same content, incl. "22+ live tutor conversations and 3 mocks — the fourth time" | EXACT |
| Debrief protocol | "watch once; extract the 5 worst moments verbatim; script the wish-sentence (tutor or Pealim); drill ×10; add all 5 to Anki; **they headline the next week's patch day**" | 500-mocks protocol: first five steps verbatim; last step re-routed: "They open next week's warm-ups and the next two tutor agendas" (D60: "Your five fixes don't get a patch day — they open next week's warm-ups and your Tutor #17 and #19 agendas") | ADAPTED (see below) |

**The one deviation, examined:** file 09's "headline the next week's patch day" is impossible to follow literally after Mocks #1–#3 — the syllabus has no patch day in Weeks 11, 12, or 13 (the only patch days are D58, *before* Mock #1, and D76's "light patch"). The workbook resolves the course's own dangling reference by routing the five fixes into the mock-fix warm-up slots (present on D61, D64, D67, D68 sheets — verified) and tutor agendas, which is where the syllabus actually puts fix work (D73: "drill ONLY the Mock-3 fix list, conversationally"). A conscious, correctly-executed adaptation of a course-internal inconsistency — the recycling still happens, on schedule, in writing.

Also matched: debrief timing ("within 24 hours" ≈ file 09's "same day or next morning"), D72 following the syllabus's 3-transcribed-exchanges variant rather than the generic 5 (the two course files differ; the workbook follows the day-specific source and still routes 3 into Anki + Tutor #21).

**Verdict: ALIGNED.** All thresholds, consequences, formats, lifeline rules and the rubric are exact; the single deviation is a documented adaptation forced by the course's own patch-day gap.

---

## 7. Stakes & tools (file 10, README)

**Evidence:**
- **Tools inventory (grepped project-wide in the workbook):** Anki (daily ticks, D58 double session, D76 "mature cards only — no new," D77 "Ten minutes of Anki, maximum" — all matching the syllabus's day-specific Anki instructions); Pealim (exactly the course's three moments: mock-fix scripting per file 09, D62 verb verification per syllabus, mock-sheet protocol); Morfix (D62 "the rest," per syllabus's "verify via Pealim/Morfix"); iTalki (Mock #3's "NEW iTalki community tutor," per file 09); voice recorder (implied by every recording checkpoint; recording log in tracker). **No invented tools** — no apps, websites, or services beyond the course's list appear anywhere.
- **Stakes integration:** the workbook references the stakes plan at the right moments and only there — D72's decision box "circle one, **tell your referee today**" (the slide affects the booked Day-90 date the referee polices); the gauntlet sheet's "Post the video — pass or fail — per your stakes plan"; "the stakes stay armed either way" on D71/D72/Mock-3 sheet (file 09's exact phrase). The workbook does not re-explain escrow/anti-charity/public declaration — correct, since file 10 is a Day-0 activity that precedes the workbook, and the howto delegates teaching to the coursebook.
- **Proof-of-work drumbeat (file 10 §4):** every Friday sheet has a "sent to partner" checkbox, and the tracker's recordings log has exactly **13 rows** (D6, 12, 18, 24, 30, 36, 42, 48, 54, 59, 65, 71, 74) — matching file 10's "Thirteen recordings also become a progress archive," with mock recordings correctly standing in as weeks 10–12's proof and D74's lap recording as week 13's. Caption: "a recording nobody hears is a rep at half weight."
- **Tutor cadence:** Part-2 divider lists tutor days 20/23/26/29/32/35/38/41 (Mon+Thu per syllabus suggestion); tutor log holds 22 sessions; gauntlet sheet says "22+ live tutor conversations" — all matching README (2×/wk from W4, 3×/wk from W8) and the syllabus's numbering #1–#22.
- **D18 booking box** ("Phase 2 starts Sunday — book 2 tutor sessions NOW") matches the syllabus's D18 checkpoint.

**Verdict: ALIGNED.** Right tools, right moments, no inventions, stakes touched exactly where the course touches them.

---

## 8. Immersion (file 08)

**Evidence:**
- The workbook does **not duplicate** immersion programming: no show names, playlists, 3-pass write-ups, or platform instructions anywhere in the workbook (grep for Kupa/Streetwise/Fauda/Shtisel/Galgalatz/Pimsleur/MasterChef/Parpar: zero hits). The howto's block table routes immersion to the coursebook, honoring file 08's ownership.
- Where immersion IS mentioned — the dayfoot tick labels — every specific label matches the syllabus/file-08 assignment for that day: D44 "(sitcom, pass 1)," D46 "(same 10 min, pass 2)," D50 "(sitcom, next 10 min ×2)," D52 "(slow-Hebrew podcast, 10 min)," D56 "(sitcom 10 min ×2)," D58 "music only — tomorrow is Mock #1," D62/64 "interview clip, pass 1/2," D68 "reality-TV clip," D70 "radio, 10 min," D74 "music only — that's the whole day. Taper means taper," D76 "watch your Mock-3 recording once and note improvements, not flaws." Part 1–2 dayfoots keep a generic "Immersion" tick (coursebook holds the specifics). Nothing contradicts file 08's caps (10–15 min, warm-up/dessert-never-meal) or its taper guidance.
- The tracker's third daily tick is Immersion, matching the README template's daily slot.
- Trivial nit: D21's dayfoot replaces the Immersion tick with "Tutor-debrief items ×5" (the syllabus's D21 *review* item), silently dropping that day's song tick; D20/23-style tutor sheets have no dayfoot at all (correct — syllabus marks tutor days "Immersion: none").

**Verdict: ALIGNED.** No duplication, no contradiction; day-level immersion labels are syllabus-accurate.

---

## Overall method-fidelity assessment

The workbook is a genuinely faithful *system implementation*, not just a content copy. Its architecture reproduces the course's actual machinery: the pencil work is explicitly mapped into the README's hour and stays within it on every sheet sampled (worst cases TIGHT, none blowing the budget, and the only out-of-hour minutes are Anki card-entry the course itself schedules at the day's edges); the Sun–Fri/sundown/Shabbat frame is structurally enforced (78/78 day labels, 13/13 Friday sundown notes, a habit grid with Shabbat deliberately blank); 32 of 33 template days instantiate the correct T1–T4 template — including the templates' hard-to-keep details like T2's deliberate misunderstanding and T3's record→gap→re-record loop; the file-07 review system's paper-facing rules (3-touch, leech→T1 fodder, breakdown ledger, monologue recycling) all have working mechanisms, with the workbook's inventions (Friday /20 self-test, circled-miss loop) explicitly subordinated to the course's real gates; the script channel matches the coursebook's letter schedule day-for-day and keeps tracing inside an optional recognition frame; and the mock/gauntlet apparatus is threshold-for-threshold exact. Where the course's own files disagree or dangle (the T4 label on D50, the phantom "next week's patch day," the 3-vs-5 post-mortem for Mock #3), the workbook consistently sides with the day-level syllabus and closes the loop — the correct fidelity choice. Remaining drifts are few, small, and listed below; none breaks the method.

### True contradictions found

**None.** No workbook mechanism contradicts a course rule. Closest calls, all short of contradiction:

1. **D62 drops its assigned T3** ("ma ani ose ba-avoda," v1): omission of a syllabus drill on the worksheet (the day's E-slot is absent entirely); D68's "v2" label presumes the missing v1. Omission, not contradiction.
2. **Mock-debrief final step re-routed** (file 09's "headline the next week's patch day" → warm-ups + tutor agendas): deviation from file 09's letter, forced by the syllabus containing no patch day in weeks 11–13; the workbook implements the intent.
3. **File 07's weekly ≥85% retention check** (and its cut-to-5-new-cards trigger) has no workbook counterpart on any Friday sheet — a gap the Friday self-test page could have absorbed in one line; the rule still lives in file 07/coursebook territory.
4. Cosmetic: Sunday "yesterday's circled miss" / Friday "tomorrow's trace boxes" wording reads literally across Shabbat; D21's dayfoot drops the immersion tick for debrief reps.

— Auditor 4 (Method & System Fidelity)
