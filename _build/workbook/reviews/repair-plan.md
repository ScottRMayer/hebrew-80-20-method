# Repair Plan — Alignment Audit Patch (Designed, Not Yet Applied)

Repair Planner output. Every edit below is written out in full: exact anchor text (verbatim from the current file), exact replacement/insert, and the matching answer-key line. Implementers execute; they do not re-derive. Line numbers are current-file references for locating anchors — always match on the quoted strings, not the numbers.

**Lexicon citations** use `#N` = row N of `04-CORE-VOCABULARY-400.md`, `05:T1/T2/T3` = tier tables of `05-VERB-TABLES.md`, `05:prep` = its inflected-preposition table. Derived adjective forms (yafa, nekhona…) are sanctioned by file 04's printed rule ("adjectives follow the same pattern: tov / tova / tovim / tovot") — each use is marked *[derived]*.

**Spelling authority:** file 05 writes the al-row persons **alai / alekha / alayikh** (stress final = default, so lowercase everywhere; the audit brief's "aleikha" is not the course spelling and is not used). im-row: **iti / itkha / itakh**. et-row: **oti / otkha / otakh**.

---

## W1. Missing grid verbs — kone, meshalem (D43) · mekhake (D56) · menase, noten, lokeakh, ozer (D64)

### W1a · `_build/workbook/sections/301-day43.html` — add kone + meshalem to the pre-learn grid

The A grid currently holds 5 of the day's 7 file-05 verbs (kam, yashen, khozer, gomer, matkhil); kone and meshalem sit only in the meaning-match line. mitkaLEakh, mit'amen, ratz are **not** file-05 verbs — they stay in the match line (mit'amen's only workbook rep lives there; do not delete it).

**Edit 1 — grid rows.** After the line
```html
      <tr><td class="stem">start (matkhil)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
```
insert:
```html
      <tr><td class="stem">buy (kone)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
      <tr><td class="stem">pay (meshalem)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
```

**Edit 2 — shrink the match to the 3 non-table verbs.** Replace:
```html
    <p class="prompt">Match the rest &mdash; bank: <i>shower &middot; buy &middot; pay &middot; work out &middot; run</i></p>
    <ol class="exlist">
      <li><span class="tl">mitkaLEakh</span> = <span class="blank"></span> &nbsp; 2. <span class="tl">kone</span> = <span class="blank"></span> &nbsp; 3. <span class="tl">meshalem</span> = <span class="blank"></span> &nbsp; 4. <span class="tl">mit'amen</span> = <span class="blank"></span> &nbsp; 5. <span class="tl">ratz</span> = <span class="blank"></span></li>
    </ol>
```
with:
```html
    <p class="prompt">Match the rest &mdash; bank: <i>shower &middot; work out &middot; run</i></p>
    <ol class="exlist">
      <li><span class="tl">mitkaLEakh</span> = <span class="blank"></span> &nbsp; 2. <span class="tl">mit'amen</span> = <span class="blank"></span> &nbsp; 3. <span class="tl">ratz</span> = <span class="blank"></span></li>
    </ol>
```

**Key — `903-answers-p3.html`, Day 43 · A.** Replace:
```
<p><b>Day 43 &middot; A</b> grid: kam / kama / kamim / kamot &middot; yashen / yeshena / yeshenim / yeshenot &middot; khozer / khozeret / khozrim / khozrot &middot; gomer / gomeret / gomrim / gomrot &middot; matkhil / matkhila / matkhilim / matkhilot. match: 1. shower &nbsp;2. buy &nbsp;3. pay &nbsp;4. work out &nbsp;5. run</p>
```
with:
```
<p><b>Day 43 &middot; A</b> grid: kam / kama / kamim / kamot &middot; yashen / yeshena / yeshenim / yeshenot &middot; khozer / khozeret / khozrim / khozrot &middot; gomer / gomeret / gomrim / gomrot &middot; matkhil / matkhila / matkhilim / matkhilot &middot; kone / kona / konim / konot &middot; meshalem / meshalemet / meshalmim / meshalmot. match: 1. shower &nbsp;2. work out &nbsp;3. run</p>
```
(Forms verbatim from 05:T2 kone row, 05:T3 meshalem row.)

**Page budget:** D43 is a 1-page tutor sheet; net growth = +2 grid rows − 2 inline match items ≈ +2 short rows. **Contingency if the built page spills:** delete the D-block line `<p class="prompt">Copy tonight's breakdowns to the tracker ledger.</p>` (lowest-information element; the instruction repeats on every tutor sheet).

### W1b · `_build/workbook/sections/314-day56.html` — mekhake 4-form mini

**Edit — after the closing `</ol>` of exercise B** (the line immediately after `…<li><span class="blank"></span> <span class="tl">sameakh!</span> (holiday greeting)</li>`), insert (D61-mekave precedent format):
```html
    <p class="prompt">New verb, all 4 forms &mdash; <span class="tl">mekhake</span> (wait): f <span class="blank"></span> &nbsp;m.pl <span class="blank"></span> &nbsp;f.pl <span class="blank"></span></p>
```

**Key — `903-answers-p3.html`, Day 56 · B.** Replace:
```
<p><b>Day 56 &middot; B</b> 1. sof shavua &nbsp;2. mesiba &nbsp;3. yom huledet &nbsp;4. matana &nbsp;5. panui &nbsp;6. asuk &nbsp;7. mekhakim &nbsp;8. khag</p>
```
with:
```
<p><b>Day 56 &middot; B</b> 1. sof shavua &nbsp;2. mesiba &nbsp;3. yom huledet &nbsp;4. matana &nbsp;5. panui &nbsp;6. asuk &nbsp;7. mekhakim &nbsp;8. khag &middot; mekhake grid: mekhaka, mekhakim, mekhakot</p>
```
(05:T3 mekhake row verbatim.) **Page budget:** +1 line on a standard 2-page day; contingency: drop warm-up item A5 (`do you (f) want a vacation?` — khufsha recycled at D56 C6).

### W1c · `_build/workbook/sections/404-day64.html` — menase, ozer, noten, lokeakh into the C grid

**Edit 1 — grid rows.** After:
```html
      <tr><td class="stem">tell a story (mesaper)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
```
insert (file-04 row order 341–344):
```html
      <tr><td class="stem">try (menase)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
      <tr><td class="stem">help (ozer)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
      <tr><td class="stem">give (noten)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
      <tr><td class="stem">take (lokeakh)</td><td class="w"></td><td class="w"></td><td class="w"></td><td class="w"></td></tr>
```
This is **ozer's first appearance anywhere in the book** — the grid row gives it the full 4-form treatment.

**Edit 2 — reclaim space (i): fold B's spoken-rep line into its exmeta.** Replace:
```html
    <div class="exhead"><span class="exlet">B</span> Build 10 questions <span class="exmeta">one real question per word &mdash; ones you can ask a stranger &middot; say it aloud, then write it</span></div>
```
with:
```html
    <div class="exhead"><span class="exlet">B</span> Build 10 questions <span class="exmeta">one real question per word &mdash; ones you can ask a stranger &middot; say it aloud, then write it &middot; then say a second one for each, aloud only</span></div>
```
and delete the line:
```html
    <p class="prompt">Now say a second one for each, aloud &mdash; don't write it.</p>
```

**Edit 3 — reclaim space (ii): cut D item 2.** Delete:
```html
      <li>She tells a story about the winter. <span class="blank full"></span></li>
```
(mesaper keeps its D66·B1 4-form re-test + key model; sipur lives at D66·A4; khoref at D45·A6 and D54·A4. Remaining D items renumber automatically 1–5.)

**Edit 4 — W3 rides here (see W3 for rationale): warm-up swaps.** Replace:
```html
      <li>weird &rarr; <span class="blank wide"></span></li>
      <li>maybe &rarr; <span class="blank wide"></span></li>
```
with:
```html
      <li>world &rarr; <span class="blank wide"></span></li>
      <li>sure / certain &rarr; <span class="blank wide"></span></li>
```

**Keys — `904-answers-p4.html`.**
Replace:
```
<p><b>Day 64 &middot; A</b> 1. KOdem kol &nbsp;2. pit'om &nbsp;3. muzar &nbsp;4. ulai &nbsp;5. asuk &nbsp;6&ndash;7. your Mock-1 fixes (Day 60 list) &mdash; no key &nbsp;8. circled miss &mdash; learner's own</p>
```
with:
```
<p><b>Day 64 &middot; A</b> 1. KOdem kol &nbsp;2. pit'om &nbsp;3. olam &nbsp;4. baTUakh &nbsp;5. asuk &nbsp;6&ndash;7. your Mock-1 fixes (Day 60 list) &mdash; no key &nbsp;8. circled miss &mdash; learner's own</p>
```
Replace:
```
<p><b>Day 64 &middot; C</b> sho'el, sho'elet, sho'alim, sho'alot &middot; one, ona, onim, onot &middot; makir, makira, makirim, makirot &middot; mesaper, mesaperet, mesaprim, mesaprot</p>
```
with:
```
<p><b>Day 64 &middot; C</b> sho'el, sho'elet, sho'alim, sho'alot &middot; one, ona, onim, onot &middot; makir, makira, makirim, makirot &middot; mesaper, mesaperet, mesaprim, mesaprot &middot; menase, menasa, menasim, menasot &middot; ozer, ozeret, ozrim, ozrot &middot; noten, notenet, notnim, notnot &middot; lokeakh, lokakhat, lokkhim, lokkhot</p>
```
(All eight rows verbatim from 05:T3.) Replace:
```
<p><b>Day 64 &middot; D</b> 1. mi sho'el, ve-mi one? &nbsp;2. hi mesaperet sipur al ha-khoref. &nbsp;3. at makira et ha-akhot sheli? &nbsp;4. hu lokeakh et ha-telefon ve-sho'el. &nbsp;5. anakhnu menasot od pa'am. &nbsp;6. hem notnim dugma. <b>Day 64 &middot; E</b> <i>model:</i> eize khalom yesh lekha? &nbsp;ma ata ma'adif &mdash; kayitz o khoref?</p>
```
with:
```
<p><b>Day 64 &middot; D</b> 1. mi sho'el, ve-mi one? &nbsp;2. at makira et ha-akhot sheli? &nbsp;3. hu lokeakh et ha-telefon ve-sho'el. &nbsp;4. anakhnu menasot od pa'am. &nbsp;5. hem notnim dugma. <b>Day 64 &middot; E</b> <i>model:</i> eize khalom yesh lekha? &nbsp;ma ata ma'adif &mdash; kayitz o khoref?</p>
```

**Page budget:** +4 grid rows − 1 prompt line − 1 translate item ≈ +2 rows net. **Contingency if the built D64 spills past 2 pages:** shrink E's two `rowline`s to one.

---

## W2. yakhol recycling — three later-book items (Weeks 6 · 9 · 12; all four forms covered)

The only frame the course models for yakhol is the bare complement — D16·C4 key: "ani lo yakhol." No infinitives anywhere.

### W2a · Week 6 — `218-day36.html` (Friday self-test, B: forms)
Swap the duplicate ba item (ba already tested at B2). Replace:
```html
      <li><span class="tl">ba</span> &rarr; f.pl &rarr; <span class="blank"></span></li>
```
with:
```html
      <li><span class="tl">yakhol</span> &rarr; m.pl &rarr; <span class="blank"></span></li>
```
**Key — `902-answers-p2.html`, Day 36 · B:** replace `4. ba'ot` with `4. yekholim` (05:T1 yakhol row). Scoring unchanged (5 items × 1 pt).

### W2b · Week 9 — `310-day52.html` (A warm-up, item 5)
Replace:
```html
      <li>do you (m) have water? &rarr; <span class="blank wide"></span></li>
```
with:
```html
      <li>I can't today. (m / f) &rarr; <span class="blank wide"></span></li>
```
**Key — `903-answers-p3.html`, Day 52 · A:** replace `5. yesh lekha mayim?` with `5. ani lo yakhol / (f) yekhola hayom.` (yakhol/yekhola 05:T1; hayom #155; frame = D16's own model + taught time word.)

### W2c · Week 12 — `408-day68.html` (A warm-up, item 5)
Replace:
```html
      <li>tasty &rarr; <span class="blank wide"></span></li>
```
with:
```html
      <li>we (f) can't tomorrow &rarr; <span class="blank wide"></span></li>
```
**Key — `904-answers-p4.html`, Day 68 · A:** replace `5. ta'im` with `5. anakhnu lo yekholot makhar` (yekholot 05:T1; makhar #156; ta'im is drilled from Week 4 onward — D21·C6, D39·A4 — safe swap).

Coverage across the three items: yekholim (W6) · yakhol + yekhola (W9) · yekholot (W12) — all 4 forms, weeks 6–12 spread.

---

## W3. The 19 never-drilled words — one printed, keyed rep each, in the word's own tagged week

Every host below is the word's own syllabus "New:" day or a later day in the same tagged week. All swapped-out material is verified over-drilled elsewhere (checked against the whole book; see the bari note in Tensions — one swap was redirected for exactly this reason).

### D28 · `210-day28.html` — etmol (#157), KHOdesh (#159), shana (#160)
**Edit 1 — C4 swap** (ma hayom? duplicates C1/C2's hayom/makhar work). Replace:
```html
      <li>What's today? <span class="blank full"></span></li>
```
with:
```html
      <li>Yesterday, today, tomorrow. <span class="blank full"></span></li>
```
**Edit 2 — C5 amend.** Replace:
```html
      <li>Every week she learns Hebrew. <span class="blank full"></span></li>
```
with:
```html
      <li>Every week, every month, every year &mdash; she learns Hebrew. <span class="blank full"></span></li>
```
**Key — `902-answers-p2.html`, Day 28 · C:** replace `4. ma hayom? &nbsp;5. kol shavua hi lomedet ivrit.` with `4. etmol, hayom, makhar. &nbsp;5. kol shavua, kol khodesh, kol shana &mdash; hi lomedet ivrit.` (all #155–160 + #101; lowercase khodesh in running text per SPEC §3.4).

### D34 · `216-day34.html` — kan (#201)
Covered inside the C5 im-mini, item 3 ("…ha-khof kan!") — see C5, workbook insert (c), Day 34. No separate edit.

### D40 · `222-day40.html` — ra (#229), atzbani (#230), khakham (#231)
**Edit 1 — C1 swap** (ein be'aya! appears three times on this page: B bank, B6 key, D3). Replace:
```html
      <li>No problem! <span class="blank full"></span></li>
```
with:
```html
      <li>He's smart, but annoyed. <span class="blank full"></span></li>
```
**Edit 2 — C3 swap** (nora is in the B bank and B3 key; one nora is kept in the new answer). Replace:
```html
      <li>It's terrible &mdash; there's no coffee! <span class="blank full"></span></li>
```
with:
```html
      <li>This coffee is bad &mdash; terrible! <span class="blank full"></span></li>
```
**Key — `902-answers-p2.html`, Day 40 · C:** replace `1. ein be'aya! &nbsp;2. ze muzar &mdash; aval matzkhik. &nbsp;3. ze nora &mdash; ein kafe!` with `1. hu khakham, aval atzbani. &nbsp;2. ze muzar &mdash; aval matzkhik. &nbsp;3. ha-kafe ha-ze ra &mdash; nora!` (khakham #231, atzbani #230, ra #229, "ha-kafe ha-ze" modeled D50·B1/D54·A1. **Do NOT touch C5** — `hu bari ve-khazak.` is bari's only rep in the book.)

### D52 · `310-day52.html` — de'a (#281), dome (#283), shone (#284)
**Edit 1 — C2 swap** (mishehu already at B1 and in the D dialogue). Replace:
```html
      <li>Someone is here. <span class="blank full"></span></li>
```
with:
```html
      <li>Do you (m) have an opinion about this? <span class="blank full"></span></li>
```
**Edit 2 — C5 swap** (lif'amim keeps its B5 slot). Replace:
```html
      <li>Sometimes we (m) speak Hebrew at home. <span class="blank full"></span></li>
```
with:
```html
      <li>Tea is similar to coffee &mdash; but different! <span class="blank full"></span></li>
```
**Key — `903-answers-p3.html`, Day 52 · C:** replace `2. mishehu po. / yesh mishehu po.` with `2. yesh lekha de'a al ze? / (to f) yesh lakh de'a al ze?` and replace `5. lif'amim anakhnu medabrim ivrit ba-bayit.` with `5. te dome le-kafe &mdash; aval shone!` (de'a #281; lekha/lakh 05:prep le-row; al #96; te #111; dome #283 "dome le-"; shone #284 — all masculine base forms, verbatim).

### D56 · `314-day56.html` — har (#315), tmuna (#316)
**Edit — C3 swap** (mesiba already at B2, the D dialogue, and the E model; khof drilled from D34). Replace:
```html
      <li>There's a party at the beach on Friday. <span class="blank full"></span></li>
```
with:
```html
      <li>The picture of the mountain is beautiful. <span class="blank full"></span></li>
```
**Key — `903-answers-p3.html`, Day 56 · C:** replace `3. yesh mesiba ba-khof be-yom shishi.` with `3. ha-tmuna shel ha-har yafa.` (tmuna #316, har #315, shel #50, yafa *[derived f of yafe #58 — precedent: "ir yafa" D31 key]*).

### D64 · `404-day64.html` — olam (#321), baTUakh (#335), ozer (#342)
olam and batuakh: warm-up swaps already specified in **W1c Edit 4** (single-word recall slots — this deliberately avoids inflecting batuakh, whose feminine betukha is NOT derivable from the printed adjective pattern). ozer: the new C-grid row (W1c Edit 1) is its 4-form drill and first-ever appearance.

### D66 · `406-day66.html` — mitragesh (#336), mud'ag (#337), siba (#323), tshuva (#325)
**Edit 1 — self-test A1 swap** (takhbiv/kaduregel recalled at D60·C2/A4, D62·B2 model, D56·A1). Replace:
```html
      <li>My hobby is soccer. <span class="blank full"></span></li>
```
with:
```html
      <li>Dani is excited today, but dad is worried. <span class="blank full"></span></li>
```
**Edit 2 — self-test A3 amend.** Replace:
```html
      <li>First of all I ask a question. <span class="blank full"></span></li>
```
with:
```html
      <li>First of all I ask a question &mdash; what's the reason? <span class="blank full"></span></li>
```
**Edit 3 — self-test B5 swap** (khadasha tested at D42·B3; agreement skill preserved; the coursebook itself models "tshuva nekhona" on Day 39). Replace:
```html
      <li>Agreement: <span class="tl">ha-dira</span> <span class="blank"></span> <span class="tl">(khadash)</span></li>
```
with:
```html
      <li>Agreement: <span class="tl">ha-tshuva</span> <span class="blank"></span> <span class="tl">(nakhon)</span></li>
```
**Keys — `904-answers-p4.html`.** In Day 66 · A replace `1. ha-takhbiv sheli ze kaduregel.` with `1. Dani mitragesh hayom, aval aba mud'ag.` and replace `3. kodem kol ani sho'el / (f) sho'elet she'ela.` with `3. kodem kol ani sho'el / (f) sho'elet she'ela &mdash; ma ha-siba?` In Day 66 · B replace `5. khadasha` with `5. nekhona` *[derived f of nakhon #215 — coursebook D39 warm-up models nakhon → nekhona verbatim]*. (mitragesh #336, mud'ag #337, aba #38, siba #323, tshuva #325 — mitragesh/mud'ag kept on third-person masculine subjects because their feminine forms are not derivable from the printed pattern.) Scoring unchanged: A and B stay 5 × 1 pt.

**Scoreboard after W3:** all 19 words have a printed, keyed rep in their own tagged week (D28×3, D34×1, D40×3, D52×3, D56×2, D64×3, D66×4... = 19 with dome+shone sharing one item and har+tmuna sharing one item). The borderline 20th (maGIa #365) stays as-is — out of the audited list; noted for a future pass.

---

## W4. Day 62 — restore the T3 "ma ani ose ba-avoda" v1 monologue

**File:** `_build/workbook/sections/402-day62.html`. **Placement:** insert a new C block between the closing `</div>` of exercise B (the one after `<li><span class="tl">ani&hellip; , ve-ani oved / (f) ovedet be-&hellip;</span> <span class="blank full"></span></li>` + `</ol>`) and `<div class="dayfoot">`:

```html
  <div class="wb-ex">
    <div class="exhead"><span class="exlet">C</span> T3 &middot; "ma ani ose ba-avoda" &mdash; v1 <span class="exmeta">speak FIRST &mdash; 90 seconds, standing, timer on &middot; write after &middot; ~4 min</span></div>
    <p class="prompt">Outline &mdash; three beats, your new words in the slots: what the job is &middot; what I do every day &middot; why I like it (or don't). Speak the whole thing, then write one line per beat:</p>
    <ol class="exlist">
      <li><span class="tl">ani oved / (f) ovedet be-&hellip; ha-avoda sheli ze&hellip;</span> <span class="blank full"></span></li>
      <li><span class="tl">kol yom ani&hellip; ve-akhar kakh ani&hellip;</span> <span class="blank full"></span></li>
      <li><span class="tl">ani ohev / (f) ohevet et ha-avoda ki&hellip;</span> <span class="blank full"></span></li>
    </ol>
    <p class="small">This is work-monologue v1 &mdash; Tutor #18 hears it tomorrow, and Day 68 rebuilds it with glue words (v2). Keep it.</p>
  </div>
```
(Matches the coursebook's own definition of the task — `172-day62.html`: "a 90-second monologue explaining your work using as many of the 15 new words as fit naturally" — and gives D68's v2 something real to rebuild. Both speaker genders in every frame. ~4 pencil-minutes.)

**What shrinks:** nothing — D62 is currently well under the 2-page budget (one 15-row table + a 3-item B block); it stays ≤ 2 pages with the new block.

**Key — `904-answers-p4.html`.** Replace:
```
<p><b>Day 62 &middot; A</b> your 15 words &mdash; verified on Pealim/Morfix, checked live at Tutor #18 &mdash; no key. <b>Day 62 &middot; B</b> <i>model shapes (your word fills the slot):</i> 1. ba-avoda sheli ani lomed davar khadash kol yom. &nbsp;2. ha-takhbiv sheli ze sport. &nbsp;3. ani more / (f) mora, ve-ani oved / ovedet be-beit sefer.</p>
```
with:
```
<p><b>Day 62 &middot; A</b> your 15 words &mdash; verified on Pealim/Morfix, checked live at Tutor #18 &mdash; no key. <b>Day 62 &middot; B</b> <i>model shapes (your word fills the slot):</i> 1. ba-avoda sheli ani lomed davar khadash kol yom. &nbsp;2. ha-takhbiv sheli ze sport. &nbsp;3. ani more / (f) mora, ve-ani oved / ovedet be-beit sefer. <b>Day 62 &middot; C</b> <i>model (your words in the slots):</i> 1. ani more / (f) mora &mdash; ani oved / ovedet be-beit sefer. &nbsp;2. kol yom ani lomed / lomedet davar khadash, ve-akhar kakh ani khozer / khozeret ha-baita. &nbsp;3. ani ohev / ohevet et ha-avoda ki ze me'anyen.</p>
```
(Model vocabulary is all ≤ D62: more/mora #87, beit sefer #84, lomed 05:T1, davar #104, khadash #60, akhar kakh #169, khozer 05:T3, ha-baita #80, me'anyen #210.)

---

## W5. Friday Anki-retention line

**File 07's rule, quoted exactly** (`07-SPACED-REPETITION.md`, Weekly self-check item 1): "Anki retention this week ≥85%? (Stats screen.) Below → cut new cards to 5/day next week; the syllabus flexes."

**The line to add** — identical in every target file, inserted **immediately after** the existing `<p class="prompt">Anki every day …</p>` line inside the Week scorecard `wb-ex` div (i.e., before that div's closing `</div>`):
```html
    <p class="prompt">Anki retention this week (Stats screen): <span class="blank"></span> % &nbsp;&middot;&nbsp; below 85% &rarr; cut new cards to 5/day next week &mdash; the syllabus flexes.</p>
```

**Target files (11):** count correction — there are **9** full /20 Fridays, not 10: `106-day06.html`, `112-day12.html`, `118-day18.html`, `206-day24.html`, `212-day30.html`, `218-day36.html`, `224-day42.html`, `306-day48.html`, `312-day54.html`. **Decision on the minis: D60 and D66 get the line too** (`318-day60.html`, `406-day66.html`) — Weeks 11 and 12 still add new cards daily, so the ≥85% check has real consequences there. **D72 (`412-day72.html`) does NOT get it:** Week 13 adds no new cards at all (D70 is the last "New:" day; D76 is "mature cards only — no new"), so the rule's consequence would be vacuous — printing a dead rule violates the course's own honesty standard.

No key changes (scorecards are unkeyed). Page budget: +1 line per Friday; every Friday sheet has scorecard-block slack at the page bottom — no displacement required.

---

## C1. Master plan "Day 22" → "Day 20" (three edits + coursebook copies)

Syllabus authority: Tutor #1 is **D20** (`02-SYLLABUS-90-DAYS.md`: "**D20 (Mon)** · **TUTOR #1.**"). Scan result: the claim exists in `01-MASTER-PLAN.md` (×3), coursebook sections `040-method.html` (×2) and `120-part2.html` (×1), the manual (×3 — see C6), and the interactive-app trio (out of bucket — see Incidental findings). `00-README-START-HERE.md` and all other md files: clean.

### C1a · `01-MASTER-PLAN.md`
1. Line 43 — replace `live tutors 2×/wk from Day 22` with `live tutors 2×/wk from Day 20`
2. Line 54 — replace `(Day 22 — first one)` with `(Day 20 — first one)`
3. Line 77 — replace `Moved to Day 22 (Week 4)` with `Moved to Day 20 (Week 4)`

### C1b · Coursebook copies (COURSEBOOK-SECTIONS bucket)
4. `_build/sections/040-method.html` line 41 — replace `tutors 2&times;/wk from Day 22` with `tutors 2&times;/wk from Day 20`
5. `_build/sections/040-method.html` line 55 — replace `Moved to Day 22 (Week 4)` with `Moved to Day 20 (Week 4)`
6. `_build/sections/120-part2.html` line 5 — replace `Live tutors begin Day 22 (2&times;/week).` with `Live tutors begin Day 20 (2&times;/week).`

---

## C2. File 05 header note — tier verbs are core even without a file-04 row

**File:** `05-VERB-TABLES.md`. **Insertion point:** a new paragraph between the "Spoken shortcut" line and the `## Tier 1` heading, i.e., immediately after:
```
Spoken shortcut: mixed groups and even many all-female groups use the m.pl form in casual speech. Learn fpl for recognition; don't sweat producing it.
```
**Insert (exact text, blank line before and after):**
```
**A note on the roster:** these tables are the verb engine's full core — including a few verbs (omer "say", roe "see", shomea "hear") that hold no numbered row in file 04's 400. They count anyway: card them, drill all 4 forms, own them like any tier-mate. The cap counts file 04's rows; the engine runs on these tables.
```
(Manual mirror: see C6, edit 7.)

---

## C3. Coursebook `_build/sections/158-day50.html` — past-tense model passage → historical present

The offending block is the `ul.sent` inside the "T4 · Re-record Day 48's monologue with glue" box (contains haya, kamti, khashavti, hitragashti, diberti, hayiti, "she-avar", the masculine-number leak "yom akhad", and English "ba-tutor session"). **Replace** the five `<li>` lines:
```html
      <li><span class="tl">ha-shavua ha-ze, be'etzem, haya yoter tov mi-shavua she-avar.</span></li>
      <li><span class="tl">kamti mukdam kim'at kol yom &mdash; rak yom akhad kamti me'ukhar.</span></li>
      <li><span class="tl">ha-mezeg avir haya mamash yafe, afilu yoter yafe me-she-khashavti.</span></li>
      <li><span class="tl">ba-tutor session, hitragashti, aval hakhi khashuv she-diberti legamrei be-ivrit.</span></li>
      <li><span class="tl">az&hellip; ze haya shavua tov. bidiyuk ma she-hayiti tzarikh.</span></li>
```
with:
```html
      <li><span class="tl">ha-shavua ha-ze, be'etzem, mamash tov.</span></li>
      <li><span class="tl">ani kam mukdam kim'at kol yom &mdash; rak be-shabat ani kam me'ukhar.</span></li>
      <li><span class="tl">ha-mezeg avir mamash yafe hayom &mdash; afilu yoter yafe me-etmol.</span></li>
      <li><span class="tl">im ha-more ani medaber legamrei be-ivrit &mdash; ve-ze hakhi khashuv.</span></li>
      <li><span class="tl">az&hellip; ze shavua tov. bidiyuk ma she-ani tzarikh.</span></li>
```
and **replace** the closing small-print line of the same box:
```html
    <p class="small" style="margin-top:5pt;margin-bottom:0">Listen once, note which glue-word insertion sounded most natural, re-record if time allows.</p>
```
with:
```html
    <p class="small" style="margin-top:5pt;margin-bottom:0">Present tense only, as always &mdash; the course time-travels with words (<span class="tl">me-etmol</span> = than yesterday), not with verb forms. A woman says: <span class="tl">kama &middot; medaberet &middot; tzrikha</span>. Listen once, note which glue-word insertion sounded most natural, re-record if time allows.</p>
```
Legality: every word ≤ D50 and in files 04/05 (shavua #158, be'etzem #271, mamash #273, kam 05:T3, mukdam/me'ukhar #172, kim'at #277, rak #276, shabat #167, mezeg avir #243, yafe #58, hayom #155, afilu #275, yoter #278, me- #54, etmol #157, im #95, more #87, medaber 05:T1, legamrei #272, ivrit #65, hakhi #280, khashuv #214, az #266, bidiyuk #274, "ma she-" chunk modeled on the D50 worksheet itself, tzarikh 05:T1; f forms kama/medaberet/tzrikha 05:T1/T3). Ten glue words demonstrated — the box's "6+ glue words" instruction still works. Bonus: this rewrite also removes the "yom akhad" masculine-counting leak and the English "tutor session" from the passage.

---

## C4. "be-eize sha'a" → "be-eizo sha'a" (agreement with sha'a, f — matches workbook + #198)

Full grep of `_build/sections/`: exactly two hits, both in `151-day43.html`.
1. Line 57 — replace `<li><span class="tl">be-eize sha'a at kama?</span> <span class="gl">(what time do you get up?)</span></li>` with `<li><span class="tl">be-eizo sha'a at kama?</span> <span class="gl">(what time do you get up?)</span></li>`
2. Line 68 — replace `<div class="line"><span class="role">T:</span> <span class="tl">be-eize sha'a ata kam?</span></div>` with `<div class="line"><span class="role">T:</span> <span class="tl">be-eizo sha'a ata kam?</span></div>`

(The interactive-app trio also contains the string once each at line 264 — out of bucket, listed under Incidental findings.)

---

## C5. et / im / al inflections — minimal honest scheduling (the design centerpiece)

**Design.** The master plan promises 5 inflected prepositions; the syllabus schedules only shel and le-. Minimal honest fix: schedule the three missing paradigms' **1st/2nd-singular persons only** — the ones a Day-90 conversation actually fires — on three existing days whose themes already contain the natural frame. One preposition per day, three days, three weeks apart:

| Day | Prep | Persons scheduled (production) | Anchor frame (verified legal) |
|---|---|---|---|
| **D34** (W6, movement) | im | iti · itkha · itakh | "ata ba iti?" — ba 05:T2, im-row 05:prep |
| **D39** (W7, agreement-under-pressure; feeds the D41 zero-English gate) | et | oti · otkha · otakh | "at mevina oti?" — file 05's own showcase sentence; mevin 05:T1 |
| **D50** (W9, filler & flow / opinions week) | al | alai · alekha · alayikh | "ma ata khoshev alai?" · "anakhnu medabrim alekha" — khoshev #263/05:T2, medaber 05:T1 |

**NOT scheduled (recognition only, per the course's spoken-shortcut precedent — "Learn fpl for recognition; don't sweat producing it"):** all 3rd-person forms (oto, ota, ito, ita, alav, aleha) and all plurals (otanu, etkhem, otam; itanu, itkhem, itam; aleinu, aleikhem, aleihem), plus the already-missing shelakhem/shelahem and lakhem/lahem of shel/le- (the audit called that trim defensible; it stays). They live in file 05's table and coursebook Appendix B, where each day-insert points. Candidate check note: "ma da'atkha al…" (#383) was evaluated for D49–51 and passed on legality but the alai person reads unnaturally in a tutor frame ("what's your opinion about me?"); khoshev/medaber + al is the natural, fully modeled alternative and was chosen instead. **(d) File 05: unchanged — the tables already exist.**

### C5 · Day 34 (im)

**(a) Syllabus — `02-SYLLABUS-90-DAYS.md`, D34 line.** Replace:
```
- **D34 (Wed)** · Focus: holekh/ba/nosea + le'an/me'eifo. New: vocab 189–202. Drill: T1 — "le'an ata holekh? ani holekh la-yam." Review: Anki. Immersion: Kupa #3 pass 2.
```
with:
```
- **D34 (Wed)** · Focus: holekh/ba/nosea + le'an/me'eifo. New: vocab 189–202. Drill: T1 — "le'an ata holekh? ani holekh la-yam." + im inflected, 1st/2nd sg only: iti/itkha/itakh — "ata ba iti?" (05→prepositions). Review: Anki. Immersion: Kupa #3 pass 2.
```

**(b) Coursebook — `_build/sections/136-day34.html`.** Insert after the closing `</div>` of the "T1 substitution · le'an ata holekh? / me'eifo ata ba?" box (the div ending with `<p style="margin-bottom:0">Finish with 3 TRUE le'an/me'eifo exchanges about your actual week &mdash; ask yourself, answer yourself, out loud.</p>`), before `<div class="box win">`:
```html
  <div class="box drill">
    <span class="boxlabel">Bonus pattern &middot; im flips to a person: iti / itkha / itakh (5 min)</span>
    <p style="margin-bottom:5pt"><span class="tl">im</span> (with) takes endings just like <span class="tl">shel</span> did on Day 8. Today only the three you'll actually fire on Day 90: <span class="tl">iti</span> (with me) &middot; <span class="tl">itkha</span> (with you, m) &middot; <span class="tl">itakh</span> (with you, f). Q&amp;A pairs, out loud &mdash; the answer flips the person:</p>
    <ul class="sent">
      <li><span class="tl">ata ba iti?</span> <span class="gl">(are you coming with me?)</span> &mdash; <span class="tl">ken, ani ba itkha!</span></li>
      <li><span class="tl">at ba'a iti la-yam?</span> &mdash; <span class="tl">ken, ani ba'a itkha.</span></li>
      <li><span class="tl">mi nosea itakh?</span> <span class="gl">(who's traveling with you? &mdash; to a woman)</span> &mdash; <span class="tl">ha-khavera sheli nosa'at iti.</span></li>
    </ul>
    <p class="small" style="margin-top:5pt;margin-bottom:0">him / her / us and the plurals live in Appendix B's preposition table &mdash; recognition only for now, same deal as fpl.</p>
  </div>
```

**(c) Workbook — `216-day34.html`.** Two edits.
*Edit 1 — displacement:* delete B cue item 4 (nosa'at is drilled in the grid directly above; le'an in cues 1–2):
```html
      <li><span class="tl">le'an at nosa'at?</span> (downtown) <span class="blank full"></span></li>
```
*Edit 2 — the im-mini:* insert after the closing `</ol>` of B (now ending with the me'eifo cue item):
```html
    <p class="prompt">im flips to a person &mdash; <span class="tl">iti</span> (with me) &middot; <span class="tl">itkha</span> (with you, m) &middot; <span class="tl">itakh</span> (with you, f). Write the Hebrew:</p>
    <ol class="exlist">
      <li>Are you (m) coming with me? <span class="blank full"></span></li>
      <li>Who is traveling with you (f)? <span class="blank full"></span></li>
      <li>I'm going with you (m) &mdash; the beach is here! (m / f speaker) <span class="blank full"></span></li>
    </ol>
```
(Item 3 also delivers kan #201 — see W3. Page: +4 lines − 1 cue line = +3; contingency if the built page spills: also cut C item 6 `From where do you (pl) come?` — it duplicates B's me'eifo cue — and its key entry `6. me'eifo atem ba'im?`.)

**Key — `902-answers-p2.html`, Day 34 · B.** Replace:
```
<p><b>Day 34 &middot; B</b> grid: holekhet, holkhim, holkhot &middot; ba'a, ba'im, ba'ot &middot; nosa'at, nos'im, nos'ot. ladder: 1. ani holekh la-khof. &nbsp;2. hi holekhet la-gan. &nbsp;3. anakhnu ba'im me-ha-shuk. &nbsp;4. ani nosa'at la-merkaz ha-ir.</p>
```
with:
```
<p><b>Day 34 &middot; B</b> grid: holekhet, holkhim, holkhot &middot; ba'a, ba'im, ba'ot &middot; nosa'at, nos'im, nos'ot. ladder: 1. ani holekh la-khof. &nbsp;2. hi holekhet la-gan. &nbsp;3. anakhnu ba'im me-ha-shuk. im-mini: 1. ata ba iti? &nbsp;2. mi nosea itakh? &nbsp;3. ani holekh / (f) holekhet itkha &mdash; ha-khof kan!</p>
```

### C5 · Day 39 (et)

**(a) Syllabus — D39 line.** Replace:
```
- **D39 (Tue)** · Focus: quality adjectives + agreement under pressure. New: vocab 210–221. Drill: T1 — noun+adj gender snap drill (20 pairs, 60 seconds). Review: Anki. Immersion: song.
```
with:
```
- **D39 (Tue)** · Focus: quality adjectives + agreement under pressure. New: vocab 210–221. Drill: T1 — noun+adj gender snap drill (20 pairs, 60 seconds). + et inflected, 1st/2nd sg only: oti/otkha/otakh — "at mevina oti?" (05→prepositions; Day 41's survival question). Review: Anki. Immersion: song.
```

**(b) Coursebook — `_build/sections/141-day39.html`.** Insert after the closing `</div>` of the "Pattern drill · T1 gender-agreement snap" box (the div ending with the `That's 20 pairs total` small-print line), before `<div class="box win">`:
```html
  <div class="box drill">
    <span class="boxlabel">Bonus pattern &middot; et flips to a person: oti / otkha / otakh (5 min)</span>
    <p style="margin-bottom:5pt">Object pronouns: <span class="tl">et</span> + a person becomes <span class="tl">oti</span> (me) &middot; <span class="tl">otkha</span> (you, m) &middot; <span class="tl">otakh</span> (you, f). This is Thursday's phase-gate survival question &mdash; drill it until it fires on its own. Out loud, both directions:</p>
    <ul class="sent">
      <li><span class="tl">ata mevin oti?</span> <span class="gl">(do you understand me?)</span> &mdash; <span class="tl">ken, ani mevin otkha.</span></li>
      <li><span class="tl">at mevina oti?</span> &mdash; <span class="tl">ken, ani mevina otakh.</span></li>
      <li><span class="tl">ani lo mevin otakh &mdash; od pa'am, le'at, bevakasha?</span> <span class="gl">(I don't understand you (f) &mdash; again, slowly, please?)</span></li>
      <li><span class="tl">ani ohev otakh!</span> <span class="gl">(I love you &mdash; to a woman. To a man: ani ohevet otkha.)</span></li>
    </ul>
    <p class="small" style="margin-top:5pt;margin-bottom:0">him / her / us and the plurals live in Appendix B's preposition table &mdash; recognition only for now, same deal as fpl.</p>
  </div>
```

**(c) Workbook — `221-day39.html`.** Two edits.
*Edit 1 — displacement:* delete B table row 8 (khazak stays drilled at C5 "khazaka" and D40's key "ve-khazak"):
```html
      <tr><td class="stem"><span class="tl">yalda</span> (f)</td><td><span class="tl">khazak</span></td><td class="w"></td></tr>
```
*Edit 2 — the et-mini:* insert after the closing `</table>` of B:
```html
    <p class="prompt">et flips to a person &mdash; <span class="tl">oti</span> (me) &middot; <span class="tl">otkha</span> (you, m) &middot; <span class="tl">otakh</span> (you, f). Write the Hebrew:</p>
    <ol class="exlist">
      <li>Do you (f) understand me? <span class="blank full"></span></li>
      <li>I don't understand you (m). (m / f speaker) <span class="blank full"></span></li>
      <li>I love you (f)! (m / f speaker) <span class="blank full"></span></li>
    </ol>
```
(Page: +4 lines − 1 table row = +3; contingency: also cut B row 7 `mora … tov` and its key entry `7. mora tova`.)

*Edit 3 — gate-day seed, `223-day41.html`:* replace
```html
    <p class="small">Seeds: <span class="tl">eikh ata margish hayom?</span> &middot; <span class="tl">ma ata ohev &mdash; ha-yam o ha-ir?</span></p>
```
with:
```html
    <p class="small">Seeds: <span class="tl">eikh ata margish hayom?</span> &middot; <span class="tl">ma ata ohev &mdash; ha-yam o ha-ir?</span> &middot; <span class="tl">ata mevin oti? / at mevina oti?</span></p>
```
(Zero added lines; no key — agenda is open. The gate now carries file 05's showcase sentence as equipment.)

**Key — `902-answers-p2.html`, Day 39 · B.** Replace:
```
<p><b>Day 39 &middot; B</b> 1. yom kashe &nbsp;2. avoda kala &nbsp;3. ir gdola &nbsp;4. bayit yashan &nbsp;5. mis'ada zola &nbsp;6. khanut khadasha &nbsp;7. mora tova &nbsp;8. yalda khazaka</p>
```
with:
```
<p><b>Day 39 &middot; B</b> 1. yom kashe &nbsp;2. avoda kala &nbsp;3. ir gdola &nbsp;4. bayit yashan &nbsp;5. mis'ada zola &nbsp;6. khanut khadasha &nbsp;7. mora tova &middot; et-mini: 1. at mevina oti? &nbsp;2. ani lo mevin / (f) mevina otkha. &nbsp;3. ani ohev / (f) ohevet otakh!</p>
```

### C5 · Day 50 (al)

**(a) Syllabus — D50 line.** Replace:
```
- **D50 (Mon)** · Focus: filler & flow. New: vocab 271–280. Drill: T4 — re-record D48's monologue, inserting az/ke'ilu/be'etzem naturally. Review: Anki. Immersion: sitcom, next 10 min ×2 passes.
```
with:
```
- **D50 (Mon)** · Focus: filler & flow. New: vocab 271–280. Drill: T4 — re-record D48's monologue, inserting az/ke'ilu/be'etzem naturally. + al inflected, 1st/2nd sg only: alai/alekha/alayikh — "ma ata khoshev alai?" (05→prepositions). Review: Anki. Immersion: sitcom, next 10 min ×2 passes.
```

**(b) Coursebook — `_build/sections/158-day50.html`.** Insert after the closing `</div>` of the T4 box (whose interior C3 just rewrote), before `<div class="box win">`:
```html
  <div class="box drill">
    <span class="boxlabel">Bonus pattern &middot; al flips to a person: alai / alekha / alayikh (5 min)</span>
    <p style="margin-bottom:5pt"><span class="tl">khoshev al</span> / <span class="tl">medaber al</span> &mdash; think about, talk about. Point it at a person: <span class="tl">alai</span> (about me) &middot; <span class="tl">alekha</span> (about you, m) &middot; <span class="tl">alayikh</span> (about you, f). Out loud, with a filler word riding along:</p>
    <ul class="sent">
      <li><span class="tl">ma ata khoshev alai?</span> <span class="gl">(what do you think about me?)</span></li>
      <li><span class="tl">be'etzem, anakhnu medabrim alekha!</span> <span class="gl">(actually, we're talking about you!)</span></li>
      <li><span class="tl">hi khoshevet alayikh, legamrei.</span> <span class="gl">(she's thinking about you (f), totally.)</span></li>
    </ul>
    <p class="small" style="margin-top:5pt;margin-bottom:0">him / her / us and the plurals live in Appendix B's preposition table &mdash; recognition only for now, same deal as fpl.</p>
  </div>
```

**(c) Workbook — `308-day50.html`.** Two edits.
*Edit 1 — displacement:* delete C item 5 (it duplicates B4's `hu shote rak mayim`):
```html
      <li>He only drinks water. <span class="blank full"></span></li>
```
*Edit 2 — the al-mini:* insert after the `<p class="small">*<span class="tl">ma she-</span> …</p>` footnote line that closes exercise B (before B's closing `</div>`):
```html
    <p class="prompt">al flips to a person &mdash; <span class="tl">alai</span> (about me) &middot; <span class="tl">alekha</span> (about you, m) &middot; <span class="tl">alayikh</span> (about you, f). Write the Hebrew:</p>
    <ol class="exlist">
      <li>What do you (m) think about me? <span class="blank full"></span></li>
      <li>Actually, we (m) are talking about you (m)! <span class="blank full"></span></li>
      <li>They (f) are talking about you (f). <span class="blank full"></span></li>
    </ol>
```
(Page: +4 lines − 1 translate item = +3; contingency: also cut A5 `I have a brother and a sister` and its key `5. yesh li akh ve-akhot` — yesh li is drilled weekly from D9.)

**Key — `903-answers-p3.html`, Day 50.** Replace:
```
<p><b>Day 50 &middot; B</b> 1. mamash &nbsp;2. be'etzem &nbsp;3. bidiyuk &nbsp;4. rak &nbsp;5. afilu &nbsp;6. kim'at &nbsp;7. legamrei &nbsp;8. az</p>
```
with:
```
<p><b>Day 50 &middot; B</b> 1. mamash &nbsp;2. be'etzem &nbsp;3. bidiyuk &nbsp;4. rak &nbsp;5. afilu &nbsp;6. kim'at &nbsp;7. legamrei &nbsp;8. az &middot; al-mini: 1. ma ata khoshev alai? &nbsp;2. be'etzem, anakhnu medabrim alekha! &nbsp;3. hen medabrot alayikh.</p>
```
and replace:
```
<p><b>Day 50 &middot; C</b> 1. kafe yoter tov mi-te. &nbsp;2. ze ha-shir hakhi tov. &nbsp;3. ani mamash ohevet muzika. &nbsp;4. be'etzem, anakhnu mevinim kim'at kol davar. &nbsp;5. hu shote rak mayim. &nbsp;6. hi medaberet pakhot hayom.</p>
```
with:
```
<p><b>Day 50 &middot; C</b> 1. kafe yoter tov mi-te. &nbsp;2. ze ha-shir hakhi tov. &nbsp;3. ani mamash ohevet muzika. &nbsp;4. be'etzem, anakhnu mevinim kim'at kol davar. &nbsp;5. hi medaberet pakhot hayom.</p>
```

---

## C6. `Hebrew-Course-Manual.html` (project root) — in-place HTML edits

**File handling note:** the manual contains a contiguous block of 126 stray NUL bytes at byte offset ~12470 (immediately after "…Then Day 1.\n"), which makes grep treat it as binary. None of the target lines contain NULs. Implementer: perform the replacements with a byte-preserving method (e.g., Python bytes-level `.replace()`), or strip the NUL block first (`tr -d '\000'`) as a one-time cleanup — either is acceptable; do not let an editor re-encode the file. The manual uses straight quotes and literal ×/—/– characters (no HTML entities in these lines except `&amp;` in "filler &amp; flow").

1. Line 423 — replace `<td>The present-tense verb engine, prepositions, questions; live tutors 2×/wk from Day 22</td>` with `<td>The present-tense verb engine, prepositions, questions; live tutors 2×/wk from Day 20</td>`
2. Line 473 — replace `(Day 22 — first one)` with `(Day 20 — first one)`
3. Line 592 — replace `<td>Moved to Day 22 (Week 4), 2×/week, rising to 3×/week Week 8</td>` with `<td>Moved to Day 20 (Week 4), 2×/week, rising to 3×/week Week 8</td>`
4. Line 678 (embedded syllabus D34) — replace `Drill: T1 — "le'an ata holekh? ani holekh la-yam." Review:` with `Drill: T1 — "le'an ata holekh? ani holekh la-yam." + im inflected, 1st/2nd sg only: iti/itkha/itakh — "ata ba iti?" (05→prepositions). Review:`
5. Line 686 (embedded syllabus D39) — replace `Drill: T1 — noun+adj gender snap drill (20 pairs, 60 seconds). Review:` with `Drill: T1 — noun+adj gender snap drill (20 pairs, 60 seconds). + et inflected, 1st/2nd sg only: oti/otkha/otakh — "at mevina oti?" (05→prepositions; Day 41's survival question). Review:`
6. Line 706 (embedded syllabus D50) — replace `Drill: T4 — re-record D48's monologue, inserting az/ke'ilu/be'etzem naturally. Review:` with `Drill: T4 — re-record D48's monologue, inserting az/ke'ilu/be'etzem naturally. + al inflected, 1st/2nd sg only: alai/alekha/alayikh — "ma ata khoshev alai?" (05→prepositions). Review:`
7. Line 3660 (embedded file 05 header, C2 mirror) — after the line `<p>Spoken shortcut: mixed groups and even many all-female groups use the m.pl form in casual speech. Learn fpl for recognition; don't sweat producing it.</p>` insert a new line:
```html
<p><strong>A note on the roster:</strong> these tables are the verb engine's full core — including a few verbs (omer "say", roe "see", shomea "hear") that hold no numbered row in file 04's 400. They count anyway: card them, drill all 4 forms, own them like any tier-mate. The cap counts file 04's rows; the engine runs on these tables.</p>
```
No manual edits are needed for the et/im/al master-plan claims themselves (lines 345/372) — C5 makes those claims true instead of softening them.

---

## Totals — files touched per implementer bucket

**WORKBOOK (26 files):**
`106-day06`, `112-day12`, `118-day18` (W5) · `206-day24`, `212-day30`, `224-day42` (W5) · `210-day28` (W3) · `216-day34` (C5c+W3) · `218-day36` (W2+W5) · `221-day39` (C5c) · `222-day40` (W3) · `223-day41` (C5c seed) · `301-day43` (W1) · `306-day48` (W5) · `308-day50` (C5c) · `310-day52` (W2+W3) · `312-day54` (W5) · `314-day56` (W1+W3) · `318-day60` (W5) · `402-day62` (W4) · `404-day64` (W1+W3) · `406-day66` (W3+W5) · `408-day68` (W2) · keys `902-answers-p2`, `903-answers-p3`, `904-answers-p4`. (`901-answers-p1` untouched.) After editing, run the SPEC §7 NUL/size check and `checks.py` on all touched files.

**COURSE-MD+MANUAL (4 files):** `01-MASTER-PLAN.md` (C1a ×3) · `02-SYLLABUS-90-DAYS.md` (C5a ×3) · `05-VERB-TABLES.md` (C2 ×1) · `Hebrew-Course-Manual.html` (C6 ×7).

**COURSEBOOK-SECTIONS (6 files):** `158-day50.html` (C3 + C5b) · `151-day43.html` (C4 ×2) · `136-day34.html` (C5b) · `141-day39.html` (C5b) · `040-method.html` (C1b ×2) · `120-part2.html` (C1b ×1).

---

## Constraint tensions resolved (decisions on record)

1. **"10 full Fridays (D6…D54)" is actually 9** (D6, 12, 18, 24, 30, 36, 42, 48, 54). Decision: those 9 + the D60/D66 minis get the retention line (11 sheets — mock weeks still add new cards, so the rule bites); **D72 excluded** because Week 13 adds no new cards and printing a consequence-free rule would violate course honesty.
2. **"aleikha" (task brief) vs "alekha" (file 05).** Closed lexicon wins: all content uses file 05's alekha / alayikh / alai, lowercase everywhere (their stress is final = default, so no CAPS per file 03).
3. **mitragesh / mud'ag / batuakh feminines (mitrageshet? mud'eget, betukha) are NOT derivable from the printed tov/tova pattern** — the pattern would generate wrong forms (*mud'aga, *batukha). Resolution: these three words are drilled only as isolated-word recall (baTUakh, olam-style) or on third-person masculine subjects (Dani/aba/hu) — no learner is ever forced to produce an untaught feminine.
4. **yakhol without infinitives.** All three W2 items use the course's own bare-complement model ("ani lo yakhol." — D16·C4) plus taught time words; no complement verb is ever needed.
5. **D64 page pressure** (+4 grid rows). Offset by folding B's spoken-rep prompt into its exmeta and cutting translate item D2 (all its words verified drilled elsewhere); stated contingency: shrink E to one rowline. Similar displacement+contingency stated for D43 (1-page tutor sheet), D34, D39, D50, D56.
6. **bari near-miss.** D40·C5 ("hu bari ve-khazak.") is bari's ONLY occurrence in the book — the khakham/atzbani swap was redirected to C1 (triple-duplicated "ein be'aya!") so the patch doesn't create a new never-drilled word.
7. **de'a technicality.** The row's chunk "lefi da'ati" already appears (D52·C4 key), but the audit flagged the bare headword; the C2-swap item drills bare "de'a" anyway ("yesh lekha de'a al ze?") — closes the finding beyond argument.
8. **ozer.** Its repair is the D64 grid row — that is simultaneously its first appearance and its full 4-form drill; no extra sentence item added (blast radius).
9. **et/im/al scope.** Production limited to 1st/2nd sg; 3rd person and plurals are recognition-only via file 05 / Appendix B, explicitly stated in each insert, mirroring the course's fpl precedent. File 05 untouched. The "ma da'atkha al…" candidate was evaluated and passed over (unnatural with alai); khoshev/medaber + al chosen instead.

## Incidental findings (NOT repaired here — surfaced for a future ticket)

- `_build/sections/151-day43.html` models the **infinitive "la'avod"** three times (lines 53, 69, 73 — "gomer la'avod", "matkhil la'avod"), spells "lifamim" (line 71) and "mitamen/mitamenet" (lines 58, 70) without the file-03 apostrophe, and line 51 contains the nonsense fragment "toda kam vetaka".
- `_build/sections/158-day50.html` warm-up box previews **kmo (#360)** and **mistader (#358)** — Week-12 words — without a preview footnote (lines 40–41).
- The interactive-app trio (`index.html`, `_build/app.html`, `The 80-20 Hebrew Method — Interactive.html`) each embed both the "Day 22" claim and "be-eize sha'a" on their single long line 264 — outside all three buckets; recommend assigning to the COURSE-MD+MANUAL implementer as a follow-up so no shipped artifact contradicts the patched books.
- `Hebrew-Course-Manual.html` carries the 126-NUL-byte block described in C6 — cosmetic corruption worth a cleanup during the C6 edit.
