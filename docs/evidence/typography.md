# overset typography rules: evidence review

Scope: OVS101, OVS102, OVS105, OVS106, OVS107, OVS111, OVS112, plus line length, line spacing, serif vs sans on screen, all-caps legibility.
Method: rule defaults read from `src/overset/rules/{structure,style,measured}.py` and `settings.py`. Every source below was fetched (page or abstract) through the web-cache fetch tool on 2026-12-16 unless flagged "not fetched / secondary". Nothing is cited from memory.

## 0. Cross-cutting warnings (read first)

1. **The Kosslyn et al. (2012) numbers in the rule docstrings are mis-described in five places.** Table 1 of the paper (rules + proportion of 140 decks violating each; strict / liberal scoring):
   - "All uppercase, all italics, or all bold typefaces are used": 80.7% strict, **55.7% liberal**. Repo says "81%" (strict only). It is one rule covering all three at once.
   - "Underlining is used": 46.4% strict, 25.7% liberal. This is *any* underlining. The repo says "underlined non-links in 46%". The paper's rule does not mention links.
   - "Serif and sans serif are mixed arbitrarily": 37.1% strict, 20.7% liberal. The repo (OVS105) says "fonts mixed arbitrarily in 37%" and uses it to justify a family *count*. The rule is about mixing serif with sans, not about how many families.
   - "The color of the text is more salient than the color of the title": 28.6% strict, 24.3% liberal. The repo (OVS111) says "text more salient than the title in 29%" and uses it for a font *size* comparison. The rule is about *color*. The nearest typographic rule, "The title is not typographically distinct", is 9.3%.
   - "Visual or auditory characteristics change even when they do not signal a change in information": 72.1% strict, 56.4% liberal. Repo (OVS112) cites 72%. The rule includes auditory changes and transitions and is not about fonts or title size.
2. **What Kosslyn measures.** 137 rules the authors derived from their own "Cognitive Communication Principles" (task analysis + literature), applied to 140 web-sampled .ppt decks (sampled 2008, Google "keyword .ppt", 15-100 slides). A deck is scored as violating if *any single slide* violates ("bad-apple-spoils-the-barrel"). The figures are prevalence of heuristic violations, not effect sizes. No deck was tested for comprehension. Studies 2 and 3 are a self-report survey (n=205) and a recognition task; neither tests any threshold in these rules. Treat Kosslyn as **a systematic coding study that shows how common a pattern is**, grade moderate for prevalence and none for harm.
3. **ANSI/INFOCOMM 3M-2011 is the wrong standard for text size.** It is "Projected Image System Contrast Ratio" (PISCR). Text-size-versus-distance is **ANSI/INFOCOMM V202.01:2016 (DISCAS), now ANSI/AVIXA V202.01:2026** (the AVIXA page lists it at $75). Paywalled. Could not read the standard itself; the formulas below come from an AVIXA-copyrighted CTS-Prep training deck (secondary).

## 1. OVS101 text-too-small (default `min_font_pt = 10`, on by default)

**What it checks.** Any run whose effective size (stated or inherited, times shrink-on-overflow scale) is below 10 pt. Layout-owned shapes skipped; table text with no stated size skipped.

### First-principles derivation
Legibility depends on visual angle, not points. Let `k` = viewing distance / on-screen height of the slide (slide is 540 pt tall at 13.33x7.5 in). A glyph of x-height `x` pt on the slide subtends `x / (540 k)` rad. Font size from x-height uses an x-height fraction of 0.46 (mean of 1049 roman typefaces, Karow 1993, as reported in Legge & Bigelow; range 0.28-0.58, so +/-25% by font).

- **Legge & Bigelow (2011), vision-science review.** Reading speed is at its maximum over x-heights of roughly 0.2 deg to 2 deg (a 10x "fluent range"; 1.4 mm to 14 mm at 40 cm). Below 0.2 deg speed falls. Book/newspaper sizes sit inside that range. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3428264/
- **DISCAS basic decision making (BDM, the category the AVIXA deck assigns to PowerPoint/word processing/spreadsheets).** Farthest viewer FV = 200 x %EH x image height, where %EH is element (lowercase letter) height as a fraction of image height; "2% to 4%, 3% is a good starting point"; closest-viewer rules also apply. Algebra: element height / FV = 1/200 rad = **17.2 arcmin = 0.286 deg**, about 1.4x stricter than Legge's 0.2 deg. Source (secondary): https://cdn.avixa.org/production/docs/default-source/default-document-library/cts-prep-aspect-ratio-and-discas-apr2020.pdf ; standard listing: https://www.avixa.org/resources/display-image-size-calculators/analytical-and-basic-decision-making-calculations
- **ISO 9241-303:2011 (displays).** Quoted by a UX agency citing DIN EN ISO 9241-303:2012, clause 5.5: minimum Latin character height 16 arcmin, system capable of 20-22 arcmin. The "character height" is the capital E, not the em. Paywalled; quote is secondary: https://uxma.com/en/insights/tool-based-accessibility

Computed minimum font size (x-height fraction 0.46; my arithmetic, `uv run python`):

| viewing distance / slide height (k) | typical situation | Legge 0.2 deg | DISCAS 0.286 deg |
|---|---|---|---|
| 2.0 | 24" monitor, ~50 cm | 8.2 pt | 11.7 pt |
| 2.5 | 15" laptop full-screen, ~50 cm | 10.2 pt | 14.7 pt |
| 3.0 | | 12.3 pt | 17.6 pt |
| 4.0 | small meeting room (DISCAS closest-viewer zone ~3-4 IH) | 16.4 pt | 23.5 pt |
| 6.0 | typical farthest viewer in a room | 24.6 pt | 35.2 pt |
| 8.0 | old "8H" farthest-viewer rule | 32.8 pt | 47.0 pt |

Inverse: 10 pt text is legible by Legge's criterion up to k = 2.4 and by DISCAS's up to k = 1.7; 12 pt to 2.9 / 2.0; 18 pt to 4.4 / 3.1; 20 pt to 4.9 / 3.4; 24 pt to 5.9 / 4.1. (Laptop distance: Shieh & Lee found a mean of about 50 cm for VDTs, quoted in Legge & Bigelow.)

### Direct experimental evidence on on-screen point size
- **Rello, Pielot & Marcos (CHI 2016), 104 participants, eye tracking on Wikipedia text, Arial, 6 sizes 10-26 pt.** Mean fixation duration fell from 255 ms (10 pt) to 241 (12), 224 (14), 208 (18), 199 (22), 204 (26); effect of size F(5,445)=66.8, p<.001. Comprehension was significantly better at 18 and 26 pt. They recommend 18 pt or larger for web text. Prior studies they review (Bernard et al.; Banerjee et al.; Beymer et al.) found 10 pt slower than 12-14 pt. Caveat: web page at about 60 cm on a 17-inch monitor, not slides. Source: https://dl.acm.org/doi/10.1145/2858036.2858204 (PDF read at https://pielot.org/pubs/Rello2016-Fontsize.pdf)
- **Kosslyn et al. (2012):** rules "Words are not large enough (i.e., greater than 20 point) to be easily read" violated by 66.4% strict / 65.0% liberal of decks; "Entries in a table are too small to be read easily" 51.4% / 48.6%. The 20 pt figure is the authors' heuristic, not tested.
- Practitioner/rule-of-thumb only (not evidence): 10/20/30, "8H rule" (farthest viewer <= 8 screen heights, text >= 1/50 screen height; https://presentationguild.org/how-big-big-enough-the-8h-rule-reveals-all/), BrightCarbon design-team survey (https://www.brightcarbon.com/blog/presentation-font-size/, which itself lists 12 pt body as a floor for sales decks and 10 pt for reports).

### Grade and verdict
- Angular-size framework: **strong** (normative standards + a peer-reviewed review; the arithmetic is deterministic).
- A point-size threshold for slides: **moderate** (it is only valid for an assumed `k`).
- **Verdict on 10 pt: supported only for decks read on a personal screen (k <= ~2.4, from Legge's threshold). Not supported for projected or meeting-room use**, where DISCAS/Legge imply 16-35 pt. It is a defensible hard floor ("nothing should be smaller than this under any use"), not a legibility target.
- **Recommended default:** keep 10 pt as the floor (hard error), but add a `viewing` preset: `screen` (floor 10-12 pt) and `room` (floor 18 pt = Rello 18 pt, Kosslyn 20 pt, DISCAS k ~3, Legge k ~4.4). Document that 10 pt means "OK at arm's length", not "OK when presented".

## 2. OVS102 off-brand-font (inactive until `fonts` is configured)

**What it checks.** Stated font family not in the configured allowlist (theme fonts pass).

- Searched for experimental evidence that brand-consistent typography improves recognition, comprehension or trust; only branding blog/agency pages came back (Monotype, Canva, HOW+HOW), none with data. None kept.
- It is a **policy-compliance rule**, not a perception rule. Evidence grade: **none (n/a)**. Verdict: **no evidence needed or available; keep off until configured, as now.** It should not claim any research basis. The one legitimate research angle is rendering fidelity (a named font that is missing falls back to a different face, changing metrics); that is an engineering point, not a cited finding.

## 3. OVS105 too-many-font-families (default off; limit `max_font_families = 2`)

**What it checks.** Distinct font families across the deck (weights/styles collapsed) exceeds 2.

- No experiment found linking the *number* of typefaces to comprehension, aesthetics or recall. Searches (font mixing, number of typefaces, perceived aesthetics) returned: Hazlett et al. 2013 (typeface *congruent with content* effects; not count), Wallace et al. 2022 (single font effects on speed), Gadhvi et al. 2024 (font type vs attention; not count). None test "N families vs N+1".
- Closest evidence is Kosslyn et al. (2012), rule "Serif and sans serif are mixed arbitrarily": 37.1% strict, 20.7% liberal of decks; and its principle "audience members assume that changes in appearance ... typeface ... convey new information". This is a theory-derived heuristic about *arbitrary* mixing, not a count, and has no outcome data. The repo's own Slides-Align result (decks people preferred used more families) goes in the same direction.
- Grade: **none** for "2"; **weak** (a single unvalidated heuristic) for the underlying idea. Verdict: **not supported; keep off by default.** If kept, reword the docstring to "arbitrary serif/sans mixing (Kosslyn heuristic)", and prefer "family not used for a consistent role" over a raw count.

## 4. OVS106 emphasis-overuse (default on; whole paragraph > 10 words in bold, italic or caps)

**What it checks.** A body paragraph of more than 10 words in which all text is bold, italic or capitalised; quotes, captions, titles exempt.

Evidence by component:
1. **Dilution of emphasis (the principle).** Lorch, Lorch & Klusewitz (1995), Contemporary Educational Psychology 20(1):51-64. College students read a 4-page text. Underlining only the target sentences ("light") improved cued recall over no underlining; underlining the targets plus half of the other sentences ("heavy") gave no benefit over control. Experiment 2 (capitalisation as the cue): capitalised targets were read slower and remembered better. Single lab, one text type; **moderate-weak**. It supports "too much emphasis cancels the benefit" for underline, and by extension (not tested) bold. https://scholars.uky.edu/es/publications/effects-of-typographical-cues-on-reading-and-recall-of-text/
2. **All-caps body text.** Arditi & Cho (2007), Vision Research 47(19):2499-2505: with a single font, **upper-case had lower size thresholds (about 0.1 log unit better) and was read faster than mixed case at 2x acuity size; the advantage vanished at larger sizes** (very small samples: 3 normal-vision readers in the main figures, 4 low-vision). They cite Tinker's finding that all-caps retards continuous reading and was preferred by about 10% of readers vs 90% for lowercase (secondary; Tinker 1963 not accessed). So: caps slow continuous reading at ordinary sizes (old, large, not re-verified here) but are not worse near the acuity limit. https://pubmed.ncbi.nlm.nih.gov/17675131/ (full text https://pmc.ncbi.nlm.nih.gov/articles/PMC2016788/). **Moderate** for "caps slows reading of paragraphs" (decades of print studies, one modern re-test disagrees at small sizes).
3. **All bold / all italic body text.** Only Kosslyn's heuristic (grouped with caps under Discriminability: "Typefaces ... all upper case, all italics, or all bold cannot be easily read"). Found no experiment isolating whole-paragraph bold or italic on slides. **None.**
4. **Threshold of 10 words.** Arbitrary; no source.
5. **Prevalence claim.** 80.7% strict, but the rule falls out of the top five when judged for importance (55.7% liberal) and is scored per deck with "any slide counts".

Verdict: **partially supported.** Concept of emphasis dilution and slower reading of all-caps paragraphs are supported at weak-to-moderate strength; bold/italic specifically and the 10-word cut have no evidence. Keep on as a low-severity warning, split the message so the caps case names reading speed and the bold/italic case names "emphasis has nothing to contrast against", and fix the docstring (81% strict; 56% liberal; deck-level).

## 5. OVS107 underline-not-link (default on)

**What it checks.** Underlined run that has no hyperlink or click action.

- **Kosslyn et al. (2012):** "Underlining is used": 46.4% strict / 25.7% liberal of decks. Not "underlined non-links"; the authors file it under Discriminability, and nothing in the principles text read gives a link rationale.
- **Nielsen Norman Group, "Guidelines for Visualizing Links"** (Alertbox): "Don't underline any text that's not a link ... underlines provide a strong perceived affordance of clickability." Expert usability guideline for web pages; no experiment in the snippet and date not verified. https://www.nngroup.com/articles/guidelines-for-visualizing-links/
- **WCAG 2.2 Failure F73** is the inverse: links must have a non-colour cue such as underline. https://www.w3.org/WAI/WCAG22/Techniques/failures/F73
- **Counter-evidence:** Lorch et al. (1995, above) used underline successfully as a sparse emphasis cue in print.
- Slides are usually presented, not clicked; the web affordance argument weakens (PDF/handout decks are the exception).
- Grade: **weak** (web convention, not slide-tested). Verdict: **weakly supported at best; recommend info-level / off by default.** If on, say "underlined text that is not a link may look clickable", not "found in 46% of decks".

## 6. OVS111 weak-title-hierarchy (default off; `min_title_ratio = 1.0`)

**What it checks.** Slide title size <= largest other text on the slide.

- **Pieters & Wedel (2004), Journal of Marketing 68(2):36-50.** 1,363 print ads, infrared eye tracking, >3,600 consumers: the text element captures attention "in direct proportion to its surface size"; the pictorial captures attention independent of size. Establishes that *size drives attention capture*, in ads, not slides. **Moderate** for the principle. https://journals.sagepub.com/doi/abs/10.1509/jmkg.68.2.36.27794 (abstract fetched; full text read via search excerpt at https://www.tilburguniversity.edu/sites/default/files/download/PietersWedel_2.pdf)
- **Kosslyn et al. (2012):** salience corollary "if salience is aligned with importance (the title or topic sentence) ... also enhance later memory". Table-1 rules: "The most important content element is not the most salient" 32.1% / 31.4%; "The title is not typographically distinct" 9.3% / 9.3%; "The color of the text is more salient than the color of the title" 28.6% / 24.3% (this last is **colour**, and is the figure the repo cites).
- No source gives a title:body ratio. A ratio of 1.0 is only the logical minimum "title is not the smallest-yet-largest thing". Big-number callouts legitimately exceed the title (the repo notes this).
- Grade: principle **moderate** (transferred from ads), threshold **none**. Verdict: **supported as a minimum sanity check, not as a tuned threshold; fine to leave off or run at info level.** Fix the docstring (colour, not size; 28.6% not 29%). Suggest excluding single-token numeric callouts.

## 7. OVS112 off-style-slide (default off; unique family on one slide, or title size >15% off the deck's mode)

- Closest source: Kosslyn "Informative Change" principle and rule 72.1% / 56.4% (includes auditory and transition changes); sub-rule "Serif and sans serif are mixed arbitrarily" 37.1% / 20.7%; "Different bullet symbols are used for entries in a list of similar items" 25.7% / 18.6%. Theory-derived, no outcome data. The 15% tolerance and 5-slide minimum have no source.
- Grade: **none/weak**. Verdict: **no evidence for the thresholds; keep off.** Useful as a consistency *signal* for a human reviewer.

## 8. Related topics

### Line length
- **Dyson & Kipping (1998), Visible Language 32(2), two experiments on screen:** 100-character lines were read *faster* than 25-character lines, comprehension did not change, and people rated 55 characters/line as easiest even though performance did not track that preference. https://journals.uc.edu/index.php/vl/article/view/5671 . A later review by Dyson summarises that longer lines (70-132 cpl across studies) were never read slower on screen than short ones (https://designregression.com/article/line-length-revisited-following-the-research, secondary).
- **WCAG 2.2 SC 1.4.8 (Level AAA, normative):** width no more than 80 characters (40 CJK). AAA is the most optional level. https://www.w3.org/WAI/WCAG21/Understanding/visual-presentation.html
- Verdict: no good evidence that long lines hurt on screen; on slides lines rarely exceed 80 cpl anyway. **Do not add a line-length rule** (or at most info-level at >100 cpl).

### Line spacing
- Rello et al. (2016): line spacings 0.8, 1.0, 1.4, 1.8 x the browser default (1.0 = 120% of font size): no significant effect on mean fixation duration (F(3,89)=0.064, p=.978); small significant effect on comprehension; "the two tested extremes (0.8 and 1.8) impair readability". **Weak-moderate** (one study, marginal effect).
- WCAG 1.4.12 (AA) is a user-override tolerance (content must survive line height 1.5x font size); 1.4.8 AAA recommends >= 1.5. Normative but about adaptability, not an authoring threshold.
- Verdict: only the extremes are supported. See proposal N3.

### Serif vs sans on screen
- Arditi & Cho (2005), Vision Research 45(23):2926-2933: fonts differing *only* in serif size (0%, 5%, 10% of cap height): no effect of serifs on RSVP or continuous reading speed; a tiny size-threshold gain explained by added letter spacing. Small sample (4 normal + 2 low vision). https://www.sciencedirect.com/science/article/pii/S0042698905003007
- Perea (2013), Psicothema 25(1):13-17: eye-tracking sentence reading, serif vs sans of one family: no differences in eye-movement measures except a minimal effect in progressive saccades; "no reason" for APA serif recommendation other than uniformity. https://pubmed.ncbi.nlm.nih.gov/23336537/
- Wallace et al. (2022), ACM TOCHI 29(4):38: hundreds of crowdsourced readers, 16 fonts size-normalised; fastest vs slowest font differed by 35% in reading speed with no comprehension difference, but individual differences were larger than any overall font effect. https://dl.acm.org/doi/10.1145/3502222
- Verdict: **no evidence for any serif/sans rule**; **strong-to-moderate** for "no systematic effect". The big lever in these papers is size and letter spacing, not serif.

### All-caps
See section 4 item 2. Short caps (labels, eyebrows) are supported as an emphasis device (Lorch 1995 Exp. 2: slower to read, better remembered). Long caps text: slower in older print studies; one modern small-n study finds no penalty near acuity limit.

## 9. New rule proposals (checkable from the .pptx or render)

| # | Name | Measures | Threshold | Source | Grade |
|---|---|---|---|---|---|
| N1 | `text-angular-size` (replaces OVS101's pt number when a viewing preset is set) | Run's x-height (font-metric aware: pt x x-height fraction) as a share of slide height, converted to visual angle for a configured `k` | Error if x-height angle < 0.2 deg (Legge); warn if < 0.286 deg (DISCAS, 17.2 arcmin). Defaults k = 2.5 (screen) and k = 4-6 (room) | Legge & Bigelow 2011; DISCAS V202.01 (secondary, paywalled); ISO 9241-303 16 arcmin cap height (secondary, paywalled) | strong (framework), moderate (preset k) |
| N2 | `tight-tracking` | Runs with negative character spacing (`spc` < 0 in `a:rPr`) or horizontal text scale < 100% on text under ~14 pt | any `spc` < 0 at small sizes | Arditi & Cho 2005: inter-letter spacing was the dominant effect on size thresholds (F[2,8]=143.9, p<.001 vs serif F=10.1); tested only added spacing, so the negative-tracking direction is an inference | weak-moderate (6 subjects) |
| N3 | `line-spacing-extremes` | Paragraph line spacing for multi-line text | warn if < 0.9x single or > 1.8x single (PowerPoint `lnSpc` pct) | Rello et al. 2016 (extremes 0.8 and 1.8 impaired readability/comprehension) | weak |
| N4 | `caps-run-length` (split out of OVS106) | Length of uninterrupted all-caps text | warn above ~2 lines or ~15 words; exempt labels | Lorch 1995 Exp. 2 (caps slow reading), Arditi & Cho 2007 intro citing Tinker; counter-evidence at small size | weak-moderate |
| N5 | `table-text-size` | Resolve and test table cell font sizes (currently skipped when unstated); inherited table-style default applies | same floor as OVS101 | Kosslyn 2012: "Entries in a table are too small" 51.4% / 48.6% of decks (a coverage gap in OVS101, not a new threshold) | moderate (prevalence only) |

Not proposed because evidence is absent or contradicts: a serif/sans mixing rule, a "max N font sizes per slide" rule (only designer rules of thumb), a line-length rule, a title:body ratio.

## 10. Bibliography (all fetched; status noted)

1. Kosslyn, S.M., Kievit, R.A., Russell, A.G., Shephard, J.M. (2012). PowerPoint presentation flaws and failures: a psychological analysis. *Frontiers in Psychology* 3:230. doi:10.3389/fpsyg.2012.00230. https://pmc.ncbi.nlm.nih.gov/articles/PMC3398435/ (full text read: Table 1, methods, results).
2. Legge, G.E., Bigelow, C.A. (2011). Does print size matter for reading? A review of findings from vision science and typography. *Journal of Vision* 11(5):8. doi:10.1167/11.5.8. https://pmc.ncbi.nlm.nih.gov/articles/PMC3428264/ (read through the fluent-range section).
3. ANSI/INFOCOMM V202.01:2016 (now ANSI/AVIXA V202.01:2026), Display Image Size for 2D Content in Audiovisual Systems (DISCAS). Paywalled ($75). Secondary read: AVIXA CTS-Prep deck https://cdn.avixa.org/production/docs/default-source/default-document-library/cts-prep-aspect-ratio-and-discas-apr2020.pdf ; AVIXA calculator/listing https://www.avixa.org/resources/display-image-size-calculators/analytical-and-basic-decision-making-calculations
4. ANSI/INFOCOMM 3M-2011, Projected Image System Contrast Ratio (contrast only; not text size). https://webstore.ansi.org/preview-pages/InfoComm/preview_ANSI+INFOCOMM+3M-201.pdf (search result only).
5. ISO 9241-303:2011 (Requirements for electronic visual displays). Paywalled; clause 5.5 quote read in secondary source https://uxma.com/en/insights/tool-based-accessibility ; standard page https://www.iso.org/standard/40098.html (search result only).
6. Rello, L., Pielot, M., Marcos, M.-C. (2016). Make it big! The effect of font size and line spacing on online readability. *CHI '16*, 3637-3648. doi:10.1145/2858036.2858204. https://dl.acm.org/doi/10.1145/2858036.2858204 ; PDF https://pielot.org/pubs/Rello2016-Fontsize.pdf (read through Table 1).
7. Arditi, A., Cho, J. (2007). Letter case and text legibility in normal and low vision. *Vision Research* 47(19):2499-2505. doi:10.1016/j.visres.2007.06.010. https://pubmed.ncbi.nlm.nih.gov/17675131/
8. Arditi, A., Cho, J. (2005). Serifs and font legibility. *Vision Research* 45(23):2926-2933. doi:10.1016/j.visres.2005.06.013. https://www.sciencedirect.com/science/article/pii/S0042698905003007
9. Perea, M. (2013). Why does the APA recommend the use of serif fonts? *Psicothema* 25(1):13-17. doi:10.7334/psicothema2012.141. https://pubmed.ncbi.nlm.nih.gov/23336537/
10. Wallace, S., Bylinskii, Z., Dobres, J., Kerr, B., et al. (2022). Towards individuated reading experiences: different fonts increase reading speed for different individuals. *ACM TOCHI* 29(4):38. doi:10.1145/3502222. https://dl.acm.org/doi/10.1145/3502222 (abstract and related-work excerpts).
11. Lorch, R.F., Lorch, E.P., Klusewitz, M.A. (1995). Effects of typographical cues on reading and recall of text. *Contemporary Educational Psychology* 20(1):51-64. doi:10.1006/ceps.1995.1003. https://scholars.uky.edu/es/publications/effects-of-typographical-cues-on-reading-and-recall-of-text/ (abstract).
12. Pieters, R., Wedel, M. (2004). Attention capture and transfer in advertising: brand, pictorial, and text-size effects. *Journal of Marketing* 68(2):36-50. doi:10.1509/jmkg.68.2.36.27794. https://journals.sagepub.com/doi/abs/10.1509/jmkg.68.2.36.27794 (abstract).
13. Dyson, M.C., Kipping, G.J. (1998). The effects of line length and method of movement on patterns of reading from screen. *Visible Language* 32(2). https://journals.uc.edu/index.php/vl/article/view/5671 (abstract).
14. W3C. WCAG 2.2: SC 1.4.8 Visual Presentation (AAA), SC 1.4.12 Text Spacing (AA). https://www.w3.org/WAI/WCAG21/Understanding/visual-presentation.html ; https://www.w3.org/WAI/WCAG21/Understanding/text-spacing ; Failure F73 https://www.w3.org/WAI/WCAG22/Techniques/failures/F73
15. Nielsen Norman Group. Guidelines for Visualizing Links. https://www.nngroup.com/articles/guidelines-for-visualizing-links/ (expert guideline, snippet read; date not verified).

Considered and dropped (not verified beyond a snippet or not evidence): Tinker (1963) *Legibility of Print* (book, not accessed; cited only via Arditi & Cho); Babayigit (2019) elementary-school caps study (snippet only, off-population); Hazlett et al. 2013 (typeface-content congruence, not relevant to count); BrightCarbon, Presentation Guild, typographymaster, presentations.ai size tables (practitioner rules of thumb, no data); Chung (2004) line spacing (peripheral vision only).
