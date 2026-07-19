# Alignment Audit 3 — Grammar Engine & the 80/20 Cut

Auditor 3 · fresh-eyes verification of `_build/workbook/sections/*.html` (94 files incl. keys 901–904) against `05-VERB-TABLES.md`, `01-MASTER-PLAN.md` §1–2, `02-SYLLABUS-90-DAYS.md`, `03-TRANSLITERATION-KEY.md`, `04-CORE-VOCABULARY-400.md`. Method: full-text extraction of every section file; regex scan of every inflected form of all 45 file-05 verbs and all 40 preposition inflections; letter-by-letter comparison of every 4-form grid answer in keys 901–904 against file 05; closed-lexicon token sweep (tl-spans, drill grids, all key text, all Hebrew script). No edits made.

---

## 1. Verb engine coverage (file 05: 10 + 12 + 23 = 45 verbs)

"4-form drilled" = a grid or forced all-4-forms production with key verification. "Recycled" = the verb is required in production on at least one later day sheet (day numbers given). All grid days land exactly on the verb's syllabus introduction day.

### Tier 1 — 10/10 drilled, 9/10 recycled

| Verb | 4-form drilled | Key verified | Recycled after intro |
|---|---|---|---|
| rotze (want) | D13 grid | ✓ exact | ✓ D16, D18, D19, D21, D24, D30, D50, D52 |
| ohev (love) | D13 grid | ✓ exact | ✓ D17–D74, ~13 days incl. D41, D51, D68, D74 |
| yakhol (can) | D16 grid | ✓ exact | **✗ after Week 3** — used D17 (A2), D18 (self-test B4), then never again in Days 19–78. Only Tier-1 verb that goes dormant; "efshar" carries the meaning later, but the conjugated verb is never revisited. |
| tzarikh (need) | D16 grid | ✓ exact | ✓ D22, D27, D52 |
| yodea (know facts) | D15 grid | ✓ exact | ✓ D18, D50, D52, D69 |
| medaber (speak) | D15 grid | ✓ exact | ✓ D16–D19, D29, D57 |
| mevin (understand) | D15 grid | ✓ exact | ✓ D16, D17, D50, D54, D70 |
| gar (live) | D14 grid | ✓ exact | ✓ D17, D20, D32, D36, D57, D67, D70 |
| oved (work) | D14 grid | ✓ exact | ✓ ~11 days through D68 |
| lomed (learn) | D14 grid | ✓ exact | ✓ D16–D18, D25, D27, D37, D70 |

### Tier 2 — 8/12 drilled

| Verb | 4-form drilled | Key verified | Recycled |
|---|---|---|---|
| okhel (eat) | D19 grid + again D22 grid | ✓ exact | ✓ D23, D24, D30, D40, D69 |
| shote (drink) | D19 grid | ✓ exact | ✓ D22–D68, ~8 days |
| holekh (go) | D34 grid | ✓ exact | ✓ D35, D36, D45, D56, D68 |
| ba (come) | D34 grid | ✓ exact | ✓ D36 (self-test forms), D37, D40, D56 |
| ose (do) | D22 grid | ✓ exact | ✓ D27–D30, D43, D46, D47, D56, D67 |
| **omer (say)** | **NEVER** | — | **✗** — omer (m) and omrot (fpl) never appear anywhere; omeret/omrim occur only inside the frozen repair chunks *ma zot omeret* / *eikh omrim* (vocab 377/378). Never a free verb. Mitigating: omer is also absent from file 04's 400 list and from the syllabus — a course-level gap the workbook inherits. |
| **roe (see)** | **NEVER as a set** | n/a | ✓ used D46 (footnoted "rides in from the verb tables"), D47, D54; all 4 forms occur *scattered* across sheets/keys (roe, roa D46; ro'im D48; ro'ot D54) but never one 4-form drill. Not in file 04 / syllabus either. |
| **shomea (hear)** | **NEVER** | n/a | ✓ used D46, D47; **shom'im (mpl) never appears anywhere**. Not in file 04 / syllabus either. |
| khoshev (think) | D49 grid + opinion frame ×4 forms D53 | ✓ exact | ✓ D51, D54, D60, D69, D70 |
| makir (know person) | D64 grid + all-4 re-test D66 | ✓ exact ×2 | ✓ D66 |
| nosea (travel) | D34 grid | ✓ exact | ✓ D31 (syllabus-matched preview), D36, D40, D66 |
| **kone (buy)** | **NEVER** | n/a | ✓ used D43 (meaning-match only), D44 (konim), D56, D68 (kona) — konot never appears. Introduced by syllabus D43; left out of the D43 grid. |
| *(kam listed under Tier 3 below)* | | | |

### Tier 3 — 17/23 drilled

| Verb | 4-form drilled | Key verified | Recycled |
|---|---|---|---|
| margish (feel) | D37 grid | ✓ exact | ✓ D38, D41, D42, D64, D66 |
| sho'el (ask) | D64 grid | ✓ exact | ✓ D66 (A3) |
| one (answer) | D64 grid | ✓ exact | ✗ only D64 itself (D64-D1); never after |
| **menase (try)** | **NEVER** | n/a | one form total (menasot, D64-D5). D64 vocab; left out of D64 grid. |
| matkhil (start) | D43 pre-learn grid | ✓ exact | ✓ D44, D68 |
| gomer (finish) | D43 grid | ✓ exact | ✓ D44, D50, D52 |
| khozer (return) | D43 grid | ✓ exact | ✓ D44, D48 |
| kam (get up) | D43 grid | ✓ exact | ✓ D44, D48, D60, D64, D66 |
| yashen (sleep) | D43 grid | ✓ exact | ✓ D44, D48 |
| kore (read) | D55 pre-learn grid | ✓ exact | ✗ never after D55 (kor'im li = frozen phrase, not this verb) |
| **meshalem (pay)** | **NEVER** | n/a | 2 forms total (meshalem D43/D44, meshalmim D44). D43 vocab; left out of D43 grid. |
| **noten (give)** | **NEVER** | n/a | one form total (notnim, D64-D6) |
| **lokeakh (take)** | **NEVER** | n/a | one form total (lokeakh, D64-D4) |
| mekabel (receive) | D46 grid | ✓ exact | ✓ D48 |
| sholeakh (send) | D46 grid | ✓ exact | ✓ D48 |
| **ozer (help)** | **NEVER** | n/a | **ZERO occurrences of any form in the entire workbook** — the only file-05 verb with no presence at all. |
| mesaper (tell) | D64 grid + all-4 re-test D66 | ✓ exact ×2 | ✓ D66 |
| mishtamesh (use) | D46 grid | ✓ exact | ✓ D48, D54 |
| **mekhake (wait)** | **NEVER** | n/a | 2 forms total (mekhakim D56, mekhakot D56 key); base form mekhake never appears. D56 vocab; no grid that day. |
| mesakhek (play) | D55 grid | ✓ exact | ✓ D60 |
| mevashel (cook) | D55 grid | ✓ exact | ✗ never after D55 |
| shar (sing) | D55 grid | ✓ exact | ✗ never after D55 |
| mekave (hope) | D61 pre-learn ("new verb, all 4 forms") | ✓ exact | ✓ D66 (A2) |

**Score: 35/45 verbs fully 4-form drilled; 10 never drilled as a 4-form set** (omer, roe, shomea, kone; menase, meshalem, noten, lokeakh, ozer, mekhake). Root-cause split: omer/roe/shomea are missing from file 04 and the syllabus (course-level); kone/meshalem (D43), mekhake (D56), and menase/ozer/noten/lokeakh (D64) are introduced by the syllabus on grid days but omitted from those days' grids (workbook-level — the D43 grid took 5 of that day's 7 file-05 verbs, the D64 grid 4 of 8). **ozer never appears in any form anywhere.**

### Form accuracy — zero errors

Every 4-form answer in keys 901–904 was compared letter-by-letter against file 05: D13 (rotze, ohev), D14 (gar, oved, lomed), D15 (medaber, mevin, yodea incl. yoda'at/yod'im/yod'ot apostrophes), D16 (tzarikh, yakhol incl. yekhola vowel change), D19 (okhel, shote), D22 (ose, okhel), D34 (holekh, ba, nosea incl. nosa'at/nos'im), D37 (margish), D43 (kam, yashen/yeshena, khozer, gomer, matkhil), D46 (mishtamesh, sholeakh/sholakhat, mekabel), D49 (khoshev), D55 (mesakhek/mesakhakim, mevashel, shar, kore/kor'im/kor'ot), D61 (mekave), D64 + D66 (sho'el, one, makir, mesaper). All prefilled m-form grid cells in the day sheets also match. Additionally, the whole-book token sweep produced **no verb-like token that deviates from a file-05 form** — the mixed-form fill answers (D44: kama/matkhilim/khozeret/meshalmim/gomeret/yeshenot; D54: khoshevet/mevinot/mishtameshet/ro'ot; D66: mesaper ×4, makir ×4) are all exact. **No 4-form grid or key deviates from file 05 by a single letter.**

---

## 2. The 5 inflected prepositions — the biggest coverage gap in the book

File 05 gives 8 persons × 5 prepositions ("memorize as songs — they're the same 9 endings"). Workbook reality:

| Preposition | Drilled where | Forms covered | Forms matching file 05 | Never drilled |
|---|---|---|---|---|
| shel | D8-B "the shel ladder — all six forms you own today"; reinforced D12-B, constant use of sheli/shelkha/shelakh through D78 | sheli, shelkha, shelakh, shelo, shela, shelanu (6/8) | ✓ all exact | **shelakhem, shelahem — never appear anywhere** |
| le- | D7/D8 (kor'im li/lo/la/lakh), D9-B/C (yesh li/lekha/lakh/lo/la + ein lanu) | li, lekha, lakh, lo, la, lanu (6/8) | ✓ all exact | **lakhem, lahem — never appear anywhere** |
| et | bare et drilled from D13 (footnoted preview) and D17 on — solid | 0/8 inflections | n/a | **oti, otkha, otakh, oto, ota, otanu, etkhem, otam — zero occurrences** (the "oto" hits in D34/D52 are the car *oto* and *oto davar*). File 05's own example "ata mevin oti?" is never practiced. |
| im | bare im drilled D17-B6 and used throughout | 0/8 inflections | n/a | **iti…itam — zero occurrences** |
| al | bare al used (khoshev al ze D54, sipur al D64, efshar lakhzor al ze) | 0/8 inflections | n/a | **alai…aleihem — zero occurrences** |

Inflections used-but-never-drilled: none (nothing outside the drilled sets ever appears — consistent, but only because 3 of the 5 paradigms are entirely absent).

**Assessment:** master plan §1 component 3 lists "5 inflected prepositions (shel, le-, et, im, al)" as core; the master plan §2 INCLUDE column repeats it. The workbook delivers 2 paradigms at 6/8 persons and omits the other 3 paradigms completely. Root cause is upstream: the syllabus (file 02) only ever schedules shel (D8) and yesh li (D9) — no day is assigned to et/im/al inflections — and the workbook's spec binds day sheets to the syllabus focus. The workbook faithfully mirrors the course but thereby inherits a real contract gap against master plan §1 and file 05. (The missing -khem/-hem persons are defensible 80/20 trimming of "you-pl/them"; the missing oti/otkha row is not — "do you understand me?" is gauntlet-critical.)

---

## 3. The six components (master plan §1) — recurring written practice?

1. **Sound production** — ADEQUATE-LIGHT. D1 is a dedicated sound page (A "Sound check": identify kh/r/tz/' in 8 words, key-verified); every sheet thereafter forces "say it aloud, then write it"; script minutes say "say the sound"; D70-E asks "which sound still fights you?" But D1 is the *only* written sound drill in 78 days — no later minimal-pair or sound-ID exercises. Sounds live mainly in recordings/tutors, so proportionate, barely.
2. **Present-tense verb engine** — STRONG with the §1 gaps. 20 grid/forced-4-form sites; D18 gate item "all 10 Tier-1 verbs × 4 forms, <3 sec each"; every Friday self-test has a conjugate/agree section; keys flawless. 10 of 45 verbs never get the 4-form treatment (§1).
3. **Noun frame** — STRONG except prepositions. Gender/agreement: D10 (yalda ktana), D12-B, D31 noun+adj grid, D39 snap grid (8 pairs), D27-C "flip the gender" whole-sentence rewrites, D54-B, D66-B5, plus "watch gender" on every translate and m/(f) dual prompts throughout. Copula drop: D2, D3, D7 (ze/zot ladders), then implicit in every sentence. yesh/ein: D9 dedicated, then recurring (D16 fills, D19, D40, D48-C3, D52 "yesh mashehu she-", D56, D60). Inflected prepositions: see §2 — the weak wall of the frame.
4. **Question toolkit** — STRONG. See §5. Weekly "Make the question" on every Friday + D64 all-10 build + answer-direction dialogues from D3 onward.
5. **~400 words + personal lexicon** — STRONG. Every sheet opens with cumulative warm-up recall (5–8 En→He items reaching back weeks); word banks and ladders recycle prior-week vocab per the ≥3-items-from-≥2-prior-weeks rule; D62 is a full personal-lexicon builder (15 slots, Pealim/Morfix verify, Anki checkbox, "goes to Tutor #18"); D70 sweeps the last new words. Lexicon sweep found zero out-of-cap items (§4).
6. **Repair & flow** — STRONG. D1 dialogue preview; D5 dedicated repair page; D41 fire drill; D70-D cold test (write all 5 from memory, book shut); 17 tutor sheets carry "Repair phrases used ▢▢▢▢▢" tallies; mock/gauntlet sheets count lifelines (eikh omrim, ×3 cap on Day 90). Flow/glue: D50 filler re-record drill, D68 glue-gap drill (az/be'etzem/ke'ilu/zot omeret/khutz mi-ze/lemashal), D69 stall moves. Matches design decision #8 ("drilled weekly forever").

---

## 4. Exclude-list sweep (master plan §2, right column)

| Excluded item | Result | Evidence |
|---|---|---|
| Past/future tense | **CLEAN** | Regex sweep for ~45 common past/future/imperative/infinitive forms: zero hits (all "kakh" matches were *akhar kakh*). Only past-tense strings in the book are the frozen chunks the course itself teaches: *lo hevanti / hevanti* (vocab 29/381), *efshar lakhzor al ze* (376). 900-answers.html even instructs that any past-tense answer "is wrong — the course time-travels with words". |
| Binyan terminology | **CLEAN** | Zero hits for binyan/pa'al/pi'el/hif'il/hitpa'el/nif'al/shoresh/"root" in all 94 files. |
| Cursive / handwriting-fluency | **CLEAN** | No "cursive" anywhere. Tracing rows framed exactly per contract: "optional recognition booster — trace, say the sound, move on" (102–109); 030-howto: "Nobody grades your handwriting on Day 90 — or ever." The few "write the letter" strings (D21/D33/D39) are English a/b/c matching, not script. |
| Full nikud | **CLEAN** | Zero Hebrew diacritic codepoints (U+05B0–U+05C7) in all 94 files; "nikud" never taught. |
| Literary/liturgical register | **CLEAN** | Spoken Tel-Aviv register throughout (sababa, yalla, eize kef, stam); no literary forms surfaced in the token sweep. |
| Construct-state teaching | **CLEAN** | No smikhut/construct instruction; only frozen chunks already in file 04 (beit sefer, beit kafe, sof shavua, arukhat boker/tzohorayim/erev, mezeg avir, yom huledet, khadar kosher, merkaz ha-ir); no novel constructs invented. |
| Vocabulary beyond the cap | **CLEAN** | Full token sweep of tl-spans + grids + keys against files 04/05 verbatim + letter names + proper names: every residue item adjudicated as (a) English meta-language, (b) agreement inflections of in-list adjectives per the taught tov/tova/tovim/tovot pattern (gdola, ktana, tova, khadasha, yafa, nekhmada, atzuva, ayefa, khola, kasha, kala, zola, khazaka, me'anyenet, amerika'it — file 04 #374 gives the f. form itself), (c) forms inside file 04 entries (arba'im/khamishim from #149), or (d) file-06 same-day previews, footnoted on-sheet per spec (mamash D13, eize yofi + akhshav D11, me'eifo D4, et D13). Hebrew-script sweep: zero out-of-list words. |
| Dual forms | **CLEAN** | Zero hits (yomayim/shvu'ayim/sha'atayim/pa'amayim/khodshayim). mayim/tzohorayim/shtayim are lexical file-04 items. |
| Ordinals past "first" | **CLEAN** | sheni/shlishi/revi'i/khamishi/shishi occur only inside file-04 day names (yom sheni…); rishon only in yom rishon; shniya = vocab 385 "one sec". No ordinal is ever taught or elicited as an ordinal. |
| Masculine counting forms | **CLEAN** | Zero hits (ekhad/shnayim/shlosha/arba'a/khamisha/shisha/shiv'a/shmona/tish'a/asara). D25 header says "feminine counting forms"; drills and keys use akhat…eser (D25-B key: khamesh, SHEva, SHTAyim, shmone, Eser, ARba, shalosh, shesh); D27 tens/time all feminine-based (esrim, shloshim, arba'im, khamishim, me'a, Elef; "ha-sha'a akhat" for 1:00 — correct). |

**Leak count: 0.**

---

## 5. Question toolkit — all 10 words, both directions

BUILD = learner writes/asks the question; ANSWER = learner produces the answer to a Hebrew question. Every Friday self-test (D6, 12, 18, 24, 30, 36, 42, 48, 54, 60, 66) has a "Make the question" block; D64-B is the all-10 build grid ("one real question per word") + D64-E fires 20 aloud.

| Word | BUILD (written) | ANSWER (written) |
|---|---|---|
| ma | D3-B, D6-C, D24-C1/C4, D30-C, D48-C2, D54-C1, D60-C2, D64 | D3-B ("write the missing question **or answer**"), D22-D, D28-D, D46-D |
| mi | D3-B6, D7-C4, D24-C5, D64; D56-B (mi ba?) | D3-B, D7-C4 ("mi hu? hu David") |
| eifo | D3-B7, D6-C, D24-C2, D36-C2, D48-C5, D64 | D4-B "answer each question in full" (ani po / hu sham), D14/D17 dialogues |
| le'an | D34-C1, D36-C3, D64 | D34-B ladder + D34-D ("la-yam! / ani nosea la-yam!") |
| me'eifo | D6-C2, D12-C4, D34-C6, D36-C4, D64 | D4-D (ani mi-nyu york), D17-D (mi-___, aval ani gar be-___) |
| matai | D11-C3, D30-C2, D48-C4, D54-C4, D60-C1, D64 | D28-C6 (translate Q+A pair) + D28-B "then answer each one ALOUD, both laps" |
| lama | D11-C4, D17-C2, D42-C2, D54-C5, D64 | D17-D (lama ivrit? → ki-answer), D51 agenda "every answer needs a lama… ki…" |
| eikh | D11-B1, D12-C1, D36-C1, D42-C1, D64, D66-B3 | D37-B "feelings ladder… then answer with the cue" (eikh ata margish? → ani ayef), D38 (10 questions each way) |
| kama | D11-B4, D27-D2, D30-C5, D64 | D25-D counting game (kama ze khamesh ve-khamesh? → eser!), D27 answers |
| eize / eizo | eize: D34-C4, D36-C5, D42-C4, D64; eizo: D48-C1 (be-eizo sha'a…), D64 | eize: D37-A5 (eize yom? — yom shishi, Q+A pair). **eizo: no written answer-direction item** — thinnest cell in the toolkit; oral only (D64-E). |

Verdict: 10/10 built in writing, 9½/10 answered in writing (eizo answered only orally). Comfortably proportionate.

---

## 6. Verdict

The workbook's grammar engine is executed with unusual discipline where it engages: every one of the ~30 four-form grids and forced-4-form drills matches file 05 letter-for-letter (including the traps — yoda'at, yekhola, nosa'at, sholakhat, mesakhakim, kor'ot), every number drill is feminine per file 04, the question toolkit is drilled in both directions nearly everywhere, and the exclude-list sweep comes back completely clean — zero past/future forms, zero binyan talk, zero nikud, zero out-of-cap vocabulary, zero dual/ordinal/masculine-number leakage across 94 files including keys. The deviations are all omissions, and they cluster in two places. First, the verb engine covers 35 of file 05's 45 verbs; the other 10 never get their 4-form moment — most defensibly the three verbs the course itself forgot to schedule (omer, roe, shomea, absent from file 04/syllabus), less defensibly the seven that ARE scheduled on grid days but left out of those days' grids (kone, meshalem on D43; mekhake on D56; menase, noten, lokeakh, and — with zero occurrences of any form in the whole book — ozer on D64), plus a genuine recycling miss: yakhol, a Tier-1 verb, is never used again after Day 18. Second, and worst: of the five inflected-preposition paradigms the master plan §1 and file 05 both put inside the 80/20 contract, the workbook drills only shel and le- (six persons each) — the et, im, and al inflections (oti, itkha, alai…) never appear once, so "ata mevin oti?", file 05's own showcase sentence, is unwritable from this workbook. That gap is inherited from the syllabus, which never schedules those inflections — but wherever the root sits, the printed product under-delivers that clause of the contract while over-delivering on everything the cut list forbids. Recommended smallest fixes: add et/im/al inflection rows to a Week-6/7 pattern slot and a D68–D74 warm-up; put the seven skipped scheduled verbs into existing grids (D43/D56/D64 have room); give yakhol one Part-3 warm-up line.
