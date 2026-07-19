# Cursive Letterform Accuracy Review — 3-Round Writer/Red-Team Collaboration (July 2026)

Commissioned after the author challenged two claims (nun descending below the line; nun's foot length).

## Method
- Round 1 (writer): drafted per-letter placement spec from teaching sources (shlomitoltchik.com, hebrewerry.com).
- Round 2 (red team): independently verified citations (several Round-1 quotes proved unverifiable), attacked weak claims, flagged source-reliability problems.
- Round 3 (arbiter): resolved disputes with EMPIRICAL evidence — measured letterform geometry in three independent sources: Playpen Sans Hebrew (school-handwriting-informed, the books' teaching face), Gveret Levin (digitized from a real adult Israeli hand), and Wikimedia Commons cursive-letter reference drawings.

## Final rulings (encoded in both books)
1. **Regular nun DESCENDS below the baseline** (+0.20 to +0.49 of letter height across all three sources; no on-line counter-example found). The author's initial belief did not hold up — moderate dip taught.
2. **Tav's foot dips below the baseline** (+0.24 to +0.44) — "slight dip only" claims from text sources were wrong.
3. **Cursive descender set is נ ת ק ך ן** — NOT the print set ק ך ן ף ץ.
4. **Cursive ף and ץ are ASCENDERS** (+0.30 to +0.55 above the top line, ~zero below baseline in all sources) — opposite of their print forms.
5. **Ascender set: ל (tallest), ט, ף, ץ.** Non-final צ rises only mildly. "Only lamed ascends" was wrong.
6. **Midline function**: honest halfway guide with four measured anchors ≈0.42–0.48 of body height: yod's bottom, he's left-leg top, kuf's stroke-2 start, pe's inner-curl end.
7. Mem does NOT exceed the top line (hebrewerry claim rejected). Mem-sofit dip is slight-to-moderate (genuinely variable across hands, 0.00–0.22 — soft spot).
8. No glyph shifts or redraws needed: Playpen's geometry sits inside the validated real-hand range for all 27 forms.

## Remaining honest uncertainty
Wikimedia reference glyphs for non-final tzadi and kuf were unavailable in this pass (two-source support only). Mem-sofit's "typical" dip is unsettled across hands.

## Addendum — teaching font switched to Ktav Yad CLM (July 18, 2026)
The author compared four Hebrew handwriting fonts against his Ulpan 1 memory and selected
**Ktav Yad CLM** (Culmus Project, GPL+font-exception — embeddable in sellable PDFs) — the classic
slanted textbook cursive. Playpen Sans Hebrew (previous) reads rounder/bouncier than ulpan charts.
Both books rebuilt around it: stroke re-extraction (with spur pruning, cusp out-and-back insertion,
attached-loop stitching for this font's crossing strokes), all 27 directions re-verified visually,
baseline recalibrated (BSHIFT 0.21), descender-aware row heights.
This font's anatomy (5th measured source, consistent with the review's categorical rulings):
deep descenders נ ק ך ן (nun dives ~0.8 body — deepest source yet); ם ת dip slightly;
tall risers א ל ף ץ (+0.9–1.0 body) with צ ג ט modest; ף ץ confirmed ascenders, no tail below.
Two-stroke letters in this hand: א ג ה צ ק (gimel's tick and tzadi's tail are true pen lifts here).
Books' zone-chart texts updated to match. Fonts kept in cursive_assets: KtavYadCLM (Medium+Bold),
gveret.ttf (comparison), Playpen (previous).

## Addendum 2 — Workbook v2 clean rebuild (July 18, 2026)
Author requested a ground-up rebuild (accumulated patches; ruling rhythm lost). Design-spec agent produced
fixed-geometry system; v2 generator (`build_workbook2.py` + `wb2.css`) replaces v1 entirely.
Key architecture: FIXED three-line rows (solid top 0.9pt / DOTTED 1.0pt midline / solid 1.4pt baseline),
full-envelope zones (asc = body, desc = 1.25×body → no letter can collide with labels or neighboring rows),
three size tiers (body 36/30/24pt by week), ALL Hebrew models glyph-composed on the ruling with true font
advances (single rendering path — no font-fallback risk), by-construction pagination (one teach block per
page, unbreakable tail groups). Curriculum, accuracy rulings, stroke diagrams carried over unchanged.
QA agent proofed all pages with pixel measurements: verdict SHIP after 3 fixes (Day-12 tail, clinic overflow,
double-break blank page). 53 pages.

## Addendum 3 — upright letterforms (July 18, 2026)
Author requested non-slanted models. Ktav Yad CLM exists only as italics, so the extraction pipeline now
de-slants every glyph mathematically (per-row shear about the baseline, tan 23.1°) before stroke tracing —
letterforms keep their exact classic shapes, made upright like ulpan wall charts. Font advances are unaffected
by baseline shear (word spacing stays true). Upright geometry changed two things: gimel's tick now connects
(one stroke), so the two-stroke set is א ה צ ק; khet is taught down-up-over-down from the top of its left leg.
All 27 directions re-verified on the upright contact sheet. Workbook v2 rebuilt (53 pp).
