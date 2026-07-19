# Round 1 — Redteam: Language Audit

**Date:** 2026-07-17 · **Files audited:** 94/94 (`_build/workbook/sections/*.html`)
**Method:** All four answer-key files (901–904) verified item-by-item against their day files (answer correctness, file-04/05 verbatim forms, gender coverage, 1:1 numbering, present-tense). Every day's B exercise and every 4-form grid checked cell-by-cell against `05-VERB-TABLES.md`. Vocab gating checked against `02-SYLLABUS` "New:" lines + file-04 week tags, D19–D42 exhaustively. All Hebrew-script rows read letter-by-letter against file-04 spellings (circle-counts recounted). Regex sweeps: forbidden `ch`, nikud codepoints, past/future forms, caps inside running `.tl` text, inflections of verbs absent from file 05. `checks.py` run: passes.

Every keyed answer was re-derived from the prompt and checked against files 04/05 before being accepted; every finding below was verified against files 03/04/05/06 before being reported.

---

## FINDINGS

### SEV1 — wrong Hebrew / wrong answer / untaught form in a prompt or key

1. `902-answers-p2.html` · Day 21 · B · item 3 · key offers feminine "**(f) tzama**" — not a Hebrew form of tzame (real f is **tzme'a**, which is itself outside files 04/05; "tzama" is a different word, "braid") · fix: delete the (f) alternative — the dialogue's B speaker is addressed as *ata*, so masculine suffices — or footnote the real form tzme'a as an explicit preview.

### SEV2 — convention violations (translit/stress-caps, gender coverage, gating/footnotes)

2. `901-answers-p1.html` · Day 4 · D · item 2 · "saBAba!" stress-capped though it completes a running dialogue line — Day 1 · D · 2 ("beseder", same class) is correctly lowercase · fix: "sababa!".
3. `901-answers-p1.html` · Day 5 · C · item 6 · "REga, ani khoshev." caps inside a full-sentence answer; file 06 prints this chunk lowercase in running use ("rega, ani khoshev") · fix: lowercase rega.
4. `901-answers-p1.html` · Day 7 · D · items 1–2 · "Ima / Aba" capped though they fill the running line "yesh ___, ___, akh ve-akhot" · fix: "ima", "aba".
5. `902-answers-p2.html` · Day 22 · B · items 5–6 · isolated equation answers "boker / erev" missing file-04 stress caps (entry: arukhat **BO**ker; cf. 903 Day 44 D "BOker" correctly capped) · fix: "BOker", "Erev".
6. `902-answers-p2.html` · Day 25 · B · items 2, 3, 5, 6 · isolated number answers lowercase ("sheva, shtayim, eser, arba") while the same day's D read-it correctly prints "SHEva · Eser" · fix: SHEva, SHTAyim, Eser, ARba.
7. `902-answers-p2.html` · Day 27 · B · item 6 · "elef" lowercase as isolated answer (file 04: **E**lef) · fix: "Elef".
8. `903-answers-p3.html` · Day 44 · B · item 2 · "mitkaLEakh" capped though it fills the running frame "hu ___ mukdam." (Day 44 A2 and Day 46 B fills, same class, are lowercase) · fix: "mitkaleakh".
9. `903-answers-p3.html` · Day 50 · B · 2, 5 ("be'Etzem", "aFIlu") + Day 52 · B · 1, 2, 6 ("MIshehu", "MAshehu", "af PA'am") + Day 56 · B · 3 ("yom huLEdet") and `904-answers-p4.html` · Day 70 · B · 2, 6 ("beYAkhad", "KEsef") · word-bank caps echoed into answers that complete running sentences · fix: lowercase in the key (caps stay in the printed banks).
10. `101-day01.html` · Day 1 · A · item 5 · isolated sound-prop "lekhem" missing file-04 stress caps while "REga" in the same list is capped (file 04: **LE**khem) · fix: "LEkhem".
11. `902-answers-p2.html` · Day 21 A · 2, Day 22 C · 3, Day 27 C · 3, Day 31 B · 5 + C · 4, Day 40 C · 4 · masculine-only keys (okhlim / lomdim / nos'im / shotim / holkhim) for unmarked "we" prompts, though the key's own convention elsewhere (D19 A3, D22 A3, D24 A3, D28 B8, D30 A3, D34 A5/C5) appends "/ (f) …" · fix: add the fpl alternatives to these six.
12. `901-answers-p1.html` · Day 13 · E + Day 17 · E · model answers masculine-only with no "(f: …)" tag, unlike every later E model (D19, D22, D28, D37, D44) · fix: append (f: rotza, ohevet) / (f: ovedet, ohevet).
13. `904-answers-p4.html` · Day 66 · B · items 3–4 · "(to f)" question alternatives contradict the printed masculine answers they must elicit ("ani margish…", "ani nosea…") — accepting "le'an at nosa'at?" endorses a gender mismatch · fix: drop the (to f) variants or print both answer genders. Same pattern: `902` Day 28 B6 ("(f)" variant under a "(m)"-locked prompt), `904` Day 68 D1 ("(f) ovedet" though the dialogue addresses B as *ata*).
14. `213-day31.html` · Day 31 · B · items 4–5, C · item 2, E prompt · require/print nosa'at and nos'im although the page's own footnote defers "all 4 forms" of nosea to Wednesday (D34); also `215-day33.html` · C · 6 (nosa'at) · fix: extend the D31 footnote to license the 4 forms, or rebuild the items around ani + nosea only.
15. `304-day46.html` (C2–C4, D1) · `305-day47.html` (A seeds) · `306-day48.html` (A4, C2) · `312-day54.html` (B5) + keys `903` (D46 C, D48 A/C, D54 B5) · **roe** and **shomea** are drilled and keyed though they appear on no syllabus "New:" line and in no file-04 row (file-05 Tier 2 only), with no preview footnote anywhere · fix: file-06-style footnote at first use (D46: "roe/shomea ride from verb-table Tier 2"), or swap the items onto mishtamesh/mekabel frames.
16. `308-day50.html` · C · item 1 (+ key `903`; also `309-day51.html` A seeds "yoter tov mi-te", "yoter mi-New York"; `312-day54.html` A4 → key "yoter me-ha-khoref") · "than = mi-/me-" is untaught grammar (file 04 gives only "yoter tov = better"; syllabus D51 frames comparison as either/or), yet D50 C1 forces the learner to produce it cold · fix: one-line preview footnote on D50 ("than = mi-"), or rephrase to the o-choice pattern.
17. `301-day43.html` · B seed + `903-answers-p3.html` · Day 48 · C · item 1 · "be-eize sha'a" pairs masculine **eize** with feminine **sha'a**; the course teaches **eizo** for f (#198) and the workbook itself models "eizo muzika" (D64) · fix: "be-eizo sha'a" (or footnote the colloquial eize-everywhere habit — but don't leave it silent in a course that grades agreement).

### SEV3 — gloss imprecision / ambiguity / polish

18. `902-answers-p2.html` · Day 20 · duplicate key entries — "Day 20 · A–C open, no key" immediately followed by "Day 20 · A model agenda" · fix: merge into one entry ("A–C open — model agenda: …").
19. `101-day01.html` · Day 1 · A footnote · "Items 3–8 are sound props … become real vocabulary in later weeks" — item 6 is toda raba, Day-1 vocab (#4) · fix: "items 3–5 and 7–8" or reword.
20. `902-answers-p2.html` · Day 24 · C · item 3 · alternative "hi rotza od kafe?" doesn't satisfy the prompt "Ask *her* if she wants more coffee" (it asks a third party about her) · fix: keep only "at rotza od kafe?".
21. `309-day51.html` · A seeds · "Tel Aviv" / "New York" capitalized English spellings inside `.tl` spans; course style everywhere else is "tel aviv" / "nyu york" (D4, D11, all keys) · fix: normalize to lowercase phonetic spellings.
22. `303-day45.html` · B seed + `305-day47.html` · A seed · "ha-mezeg avir" puts the article on a construct head (standard: mezeg ha-avir); colloquially attested but a tutor may correct it mid-course · fix: "eikh mezeg ha-avir hayom?" or drop the ha-.
23. `313-day55.html` · B seed · "ani mesakhek/mesakheket sport" is unidiomatic (natives: ose/osa sport; mesakhek takes a specific game) · fix: "ani ose/osa sport" (ose taught D22) or "ani mesakhek/mesakheket kaduregel".
24. `903-answers-p3.html` · Day 60 · A · item 1 · "le-khadar kosher" (indefinite) against the prompt's "the gym" — and against `408-day68.html` B2's own "la-khadar kosher" · fix: "la-khadar kosher".
25. `207-day25.html` · E · writing your phone number "in words" requires zero (**efes**), which is not in the 400 (rows 138–147 have no 0) · fix: preview efes with a footnote, or switch the task to prices/counting 1–10 forward and back.
26. `308-day50.html` · B · item 3 (printed frame) + `310-day52.html` · A · item 2 (learner must produce; key `903`) · "ze bidiyuk ma she-ani rotze/rotza" uses the untaught free relative "ma she-" ("what that…") · fix: footnote it as a frozen chunk at D50, so D52's production item is fair.

---

## Summary

**Counts:** SEV1 = 1 · SEV2 = 16 · SEV3 = 9 · total 26 findings across 18 files.

**The 3 most systemic patterns:**
1. **Stress-CAPS drift in the answer keys.** Caps are echoed from word banks and file-04 entries into answers that complete running sentences, while genuinely isolated answers (numbers, BOker/Erev, LEkhem) miss their caps — the same context class is treated three different ways, sometimes within one day (D25 B vs D25 D). One uniform rule fixes findings 2–10: file-04 CAPS only when the answer stands alone against an isolated prompt (single-word answers, read-its, grids); lowercase whenever the answer completes or forms a sentence/dialogue line.
2. **Gender coverage in the key is 90% right, which makes the misses expensive.** Unmarked "we" prompts keyed masculine-only (6 items), two E models without the (f:) tag, and three gender-contradictory "(f)/(to f)" alternatives — in a course whose rubric explicitly grades gender agreement (findings 11–13).
3. **A handful of items outrun the course's own teaching order.** roe/shomea (no syllabus day, no footnote), nosea's 4 forms demanded three days before the page's own footnote says they arrive, comparative "than = mi-", the "ma she-" relative, and "be-eize sha'a" against the taught eize/eizo split (findings 14–17, 26). Each needs either a file-06-style preview footnote or a one-line rephrase — the footnote machinery already exists and is used well elsewhere.

**What held up under attack (worth saying):** all 4-form grids and their keys match file 05 exactly, incl. the traps (yoda'at, tzrikha, nosa'at, lokkhim-class squeezes, shoLAkhat, mesakhakim, ro'ot); answer-key numbering is 1:1 with the exercises everywhere; no past/future forms outside the sanctioned hevanti chunks; no "ch", no nikud, no misspelled Hebrew script (all circle-count answers verified); the m-locked prompts correctly quarantine table-less verbs (ratz, mit'amen, sokhe, metayel, mokher); mock sheets and Day-90 sheet match file 09 verbatim; D60/D66 follow the /10 mock-week scoring convention and D72 has no self-test, per spec.

**CLEAN files (76):**
000-cover · 010-copyright · 020-toc · 030-howto · 040-tracker · 100-part1 · 200-part2 · 300-part3 · 400-part4 · 500-mocks · 510-gauntlet · 900-answers ·
102–118 (Days 2–18) · 201–206 (Days 19–24) · 208–212 (Days 26–30) · 214 (Day 32) · 216–224 (Days 34–42) · 302 (Day 44) · 307 (Day 49) · 311 (Day 53) · 314–318 (Days 56–60) · 401–418 (Days 61–78).

**Files with findings (18):** 101, 207, 213, 215, 301, 303, 304, 305, 306, 308, 309, 310, 312, 313, 901, 902, 903, 904.
