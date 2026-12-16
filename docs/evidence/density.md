# Evidence review: slide density / structure rules in overset

Scope: OVS203, OVS209, OVS210, OVS211, OVS301, OVS007, OVS008, plus title-as-assertion, one-idea-per-slide, text-vs-narration redundancy.
Method: every source below was fetched (publisher, PubMed, PsycNet, ERIC, ScienceDirect abstract, ResearchGate full-text or PDF) and title/authors/year/venue checked. Where only an abstract was available this is stated. Sources that could not be verified were dropped.
Current defaults (from src/overset/settings.py, rules/*.py): max_words=90; max_bullets=4; max_bullet_lines=2; max_bullet_depth=2; OVS301 off by default; OVS007 off, min_whitespace=0.25; OVS008 off, clutter_spread=3 MADs.

## Headline finding: one source carries four rules, and it does not validate any threshold

Kosslyn, Kievit, Russell & Shephard (2012) is cited in the OVS209, OVS210 and OVS211 explanations. The full text of Study 1 was read: of Study 1. It is a prevalence study: 140 web-found .ppt decks, two coders applying a 137-item checklist the authors had written from their own earlier book (Kosslyn 2007). A deck counts as "violating" a rule if ANY slide breaks it ("bad apple spoils the barrel"). The paper measures how often the authors' own rules are broken, not whether breaking them hurts audiences. Its own discussion calls the line limit "a heuristic": "no more than two lines per bullet is based on the idea that no more than four concepts should be held in working memory ... and in general two lines of text convey about four concepts." The "four" is imported from Cowan (2001), and "two lines = four concepts" is asserted, not measured. Studies 2-3 are a survey of reported annoyance and a slide-recognition task, neither tests learning at a threshold.

Strict-scoring figures from Table 1 (verified): ">4 bulleted items in a single list" 91.4% strict / 87.9% liberal; ">2 lines per bulleted sentence" 91.4% / 87.1%; "hierarchical organization of lists not used, with no more than four items at each level" 85.7% / 83.6%; "slides contain more than what can be read aloud in about 1 min" 31.4% / 31.4%; "visual or auditory characteristics change even when they do not signal a change in information" 72.1% / 56.4%; "a consistent and distinctively formatted slide does not signal the beginning of each new part" 31.4%.

Correction needed in OVS211's explanation: it says Kosslyn found "lists nested past a shallow hierarchy in 86% of sampled decks". The 86% rule is the OPPOSITE direction: long lists that lack hierarchical grouping into sets of at most four. Kosslyn recommends hierarchy, not a depth cap. No source in this review supports a nesting-depth limit of 2.

---

## Per-rule entries

### OVS203 too-many-words (max_words = 90 per slide)
**Checks:** total word count on a slide over 90.
**Evidence found**
- Reading speed anchors the arithmetic. Brysbaert (2019), Journal of Memory and Language 109:104047, doi:10.1016/j.jml.2019.104047, meta-analysis of 190 studies / 18,573 adults: silent reading of English non-fiction averages 238 wpm (fiction 260; most adults 175-300); oral reading 183 wpm; audiobook-type speech 140-180 wpm per the paper's text. So 90 words is about 23 s of silent reading, about 30-39 s at speech rate. Reading while the speaker talks forces the audience to choose between reading and listening.
- Cost of text on slides while someone talks: Savoy, Proctor & Salvendy (2009), Computers & Education 52(4):858-867, doi:10.1016/j.compedu.2008.12.005. N = 62 Purdue students, quiz decomposed by information channel: students retained 15% less of the information delivered verbally during PowerPoint than in a plain lecture. Small, one course, one lecture; self-selected no-lecture group. Moderate-weak.
- Aggregate effect of "PowerPoint vs none": Baker, Goodboy, Bowman & Wright (2018), Computers & Education 126, 48 studies, g = 0.067 (95% CI -0.103 to 0.236): no average effect on college learning. Slide presence is neutral on average; design matters, which says nothing about 90.
- Kosslyn's own time-based rule ("more than can be read aloud in about 1 min") at 183 wpm oral rate is about 180 words, twice the overset default.
- Noetel et al. (2021), Review of Educational Research, overview of 29 reviews / 1,189 studies: good multimedia design matters more for complex material and in system-paced settings such as lectures. Supports "density matters in live talks", but no word threshold.
**Found nothing** that experimentally compares slide word-count levels and identifies 90 (or any number) as a threshold. 10/20/30, "six words per line" and similar numbers have no study behind them found; did not cite them.
**Grade:** weak (mechanistic reasoning plus two small/indirect empirical results; no threshold study).
**Verdict:** no evidence for 90 specifically; direction (less text while speaking is better) is plausible. Keep only as an explicitly labelled coarse heuristic. If kept, justify in the docs by reading time (about 25 s at 238 wpm is about 100 words; 1 min of speech is about 180 words), not by citation. Consider default 120 and warn-level, or keep as is and describe it as a heuristic. Do not claim research support for 90.

### OVS209 too-many-bullets (max_bullets = 4 per list level)
**Checks:** sibling bullets at one level more than 4.
**Evidence**
- Origin of the 4: Cowan (2001), Behavioral and Brain Sciences 24(1):87-114, doi:10.1017/S0140525X01003922 (PsycNet/PubMed/Cambridge verified): capacity limit of about 3-5 chunks in short-term memory under conditions that block rehearsal and chunking. Miller (1956), Psychological Review 63(2):81-97, doi:10.1037/h0043158: the "seven" came from absolute-judgement and span experiments; Miller himself called the recurrence of seven possibly a "pernicious, Pythagorean coincidence" and stressed recoding into chunks. Neither study used a visible list of text items that the viewer can re-read. A bullet list on a screen is external memory; the capacity limit applies to what must be held without looking. Applying 7+/-2 or 4 as "max bullets" is an extrapolation.
- Kosslyn et al. (2012): prevalence only (see headline). 91% of decks have a list over 4 items; that shows the rule is commonly broken, not that it is harmful.
- Kosslyn et al. summarise Mahar et al. (2009) as finding simultaneous list display gave better memory on only 2 of 9 items than item-by-item build; did not fetch Mahar, so this is second-hand and not relied on.
- Bullets and recall: Alley et al. (2006) below found bullet-to-sentence-headline conversions help recall, but that is confounded with removing the bullet list.
**Grade:** weak.
**Verdict:** not supported as a research-derived threshold; at best a plausible chunking heuristic. Recommend keeping it but off by default or at a looser default (for example 6), and rewording the explanation to say "heuristic from Cowan 2001, not tested on slides". Remove the statement that Kosslyn "found" lists over four harmful.

### OVS210 long-bullet (max_bullet_lines = 2 rendered lines)
**Checks:** a bullet paragraph renders on more than 2 lines.
**Evidence**
- Kosslyn et al. (2012): 91% of decks (strict) have a bullet over two lines; the "two lines = about four concepts" link is an author assertion.
- Mechanistic support for shorter on-slide text: Adesope & Nesbit (2012), Journal of Educational Psychology 104(1):250-263, doi:10.1037/a0026147, meta-analysis of 57 studies (33 reports): presenting a few key terms from the narration beat presenting verbatim narration as text; spoken+written did not beat written-only, and beat spoken-only mainly for low-prior-knowledge learners, system-paced, picture-free material. Mayer & Johnson (2008), J. Educational Psychology 100(2):380-386, doi:10.1037/0022-0663.100.2.380: 2-3 word on-screen phrases next to the diagram gave a retention benefit (d = 0.47 and 0.70 in two experiments) but not transfer; the authors tied the benefit to the text being short and guiding attention. So "short" text helps, but the experiments contrast 2-3 words with full sentences, not 2 lines with 3 lines.
**Grade:** weak (direction supported by meta-analysis on a different manipulation; threshold unsupported).
**Verdict:** direction supported, threshold not tested. Keep (2 lines is a reasonable, easily measured proxy for "sentence-length text") but document it as a heuristic. A rendered-line count also depends on font size and box width, so it conflates layout with wordiness; a words-per-bullet limit would be more portable.

### OVS211 bullet-depth (max_bullet_depth = 2)
**Checks:** bullet nesting deeper than 2 levels.
**Evidence:** none found. Kosslyn's related rule is about adding hierarchy to long lists (groups of at most four), not capping depth. Cowan's chunking argument cuts both ways: hierarchy can help. Found no experiment on slide outline depth and comprehension.
**Grade:** none.
**Verdict:** no evidence. Recommend keeping off by default (or removing), and fix the explanation text, which currently misattributes the 86% figure. If kept, call it a style convention.

### OVS301 repeated-layout (two consecutive slides on the same layout; off by default)
**Evidence:** none for penalising repetition. The nearest research points the other way. Kosslyn et al. (2012) "Informative Change" principle: viewers treat any change in appearance as meaningful, so arbitrary variation misleads (72% of decks strict violated "visual characteristics change even when they do not signal a change in information"); they recommend a distinctive, consistent slide to mark the start of each new section (missing in 31% of decks). That favours consistency within sections and variation only at structural boundaries. Again prevalence-only, no outcome test. Found no study showing that varying layout from slide to slide improves attention or retention in a slide talk.
**Grade:** none.
**Verdict:** no evidence; the rule's premise is unsupported and arguably inverted. Recommend removing, or keeping off by default with the note that it is a style preference. Consider replacing with the positive form: "section boundaries use a distinct layout" (see proposals), which at least matches an (unvalidated) Kosslyn principle.

### OVS007 crowded-slide / whitespace (min_whitespace = 0.25, off by default)
**Evidence**
- Chaparro, Baker, Shaikh, Hull & Brady (2004), "Reading online text: a comparison of four white space layouts", Usability News 6.1 (Wichita State): N = 18, web text with 10 mm vs 2 mm margins; margins read slower (p = .07) but comprehension higher (F(1,17) = 8.34, p = .01); leading no effect. Single small study, text passages not slides.
- Van Overschelde et al. (2005, "A blank look in reading", Experimental Psychology 52(3):213-223, PubMed 16076069 verified): extra inter-line blank space sped reading and improved word identification; extra inter-letter space slowed it. Reading-level typography, not slide area share.
- Nothing I found links "share of slide area left empty" to comprehension, nor gives a threshold. The 0.25 default is a corpus percentile (settings.py comment), which describes what decks look like, not what works.
**Grade:** none-to-weak.
**Verdict:** no evidence for a threshold; keep off by default (already is). Do not cite research for the default.

### OVS008 cluttered-slide (edge density > deck median + 3 MADs, off by default)
**Evidence:** Rosenholtz, Li & Nakano (2007), "Measuring visual clutter", Journal of Vision 7(2):17, doi:10.1167/7.2.17 (PubMed verified): feature congestion and subband entropy correlate with visual-search performance in complex natural-image and search-in-clutter displays; Edge Density (Mack & Oliva 2004) is tested as a third measure and correlates with search performance too, but is blind to colour variability, which the paper shows matters. All stimuli are search displays and scenes, not slides, and there is no slide threshold. The relative-to-deck MAD rule is a reasonable outlier detector but is an engineering choice, not evidence-derived, and it will flag a dense chart in a text-light deck as "cluttered".
**Grade:** weak for the metric (perception research on search; not validated on slides).
**Verdict:** metric is defensible as a proxy; the threshold has no evidence. Keep off by default, describe as "visual-complexity outlier", not "clutter that hurts comprehension".

---

## Rules in scope with no current rule

### Title as full-sentence assertion
**What the research shows:** Alley, Schreiber, Ramsdell & Muffo (2006), "How the design of headlines in presentation slides affects audience retention", Technical Communication 53(2):225-234. Four sections of a 136-202-student geoscience course, same instructor; two sections saw phrase-headline slides, two saw succinct sentence headlines (max two lines; bold sans, left-aligned) with visual evidence replacing bullet lists. On 15 exam questions whose answers sat in the headline (versus the body in the old slides): 79% correct vs 69%, chi-square p < .001; 7 of 15 questions significantly better, 2 significantly worse (ratios from 2.5 to 0.82). Large effects on the two items that had no headline (23% to 57%) or a question headline (24% to 58%).
**Caveats (stated in the paper):** different semesters/cohorts (control-question scores differed: 87.9, 86.1, 82.5, 79.1%), size/bold/position changed along with wording, bullets removed. The "headline" effect is confounded with emphasis. Questions where information sat in the same place in both designs showed no difference (73% vs 74%).
Garner & Alley (2013), International Journal of Engineering Education 29(6), n = 110 engineering students: assertion-evidence slides (sentence headline + visual evidence, designed to follow six multimedia principles) gave superior comprehension, fewer misconceptions, lower perceived cognitive load and stronger delayed recall than default-PowerPoint slides. Bundle of changes; cannot isolate the headline.
**Grade:** moderate-weak (quasi-experimental field studies, consistent direction, confounded).

### One idea per slide / segmenting
Rey, Beege, Nebel, Wirzberger, Schmitt & Schneider (2019), Educational Psychology Review 31:389-419, doi:10.1007/s10648-018-9456-4: 56 investigations, 88 comparisons; segmenting gives small-to-medium gains in retention and transfer, lowers cognitive load, increases learning time. But the manipulation is breaking continuous instruction (mostly animations/narration) into learner-paced or system-paced chunks, not "fewer topics per slide". It supports splitting a talk into paced pieces, which is only loosely the same thing. **Grade:** strong for segmenting itself, weak for applicability to slide-count/idea-count rules. "Idea" cannot be measured from XML anyway.

### Text vs narration redundancy
Adesope & Nesbit (2012, above) and Mayer & Johnson (2008, above) give the best evidence: verbatim on-screen text duplicating narration is no better than text alone and is outperformed by on-screen key terms; short 2-3 word cues add a retention benefit. Noetel et al. (2021) lists signaling, coherence, segmentation, contiguity and verbal-redundancy effects as having meta-analytic support (did not verify the sign convention they use for "verbal redundancy"). Caveat: these are computer-paced learning materials with scripted narration; a live speaker is not reading the notes verbatim. **Grade:** moderate for the principle, weak for transfer to lint.

---

## New-rule proposals

1. **Notes-verbatim duplication** (name: slide-text-duplicates-notes). Measures: share of a slide's text words that also appear, in order, in its speaker notes (shingled n-gram overlap) when the slide body is over N words. Threshold: over about 60% overlap and over about 25 words. Source: Adesope & Nesbit 2012; Mayer & Johnson 2008. Grade: moderate principle, weak fit (notes are not necessarily spoken). Ship off by default and word as "text restates your notes; consider key terms".
2. **Sentence title** (title-is-assertion). Measures: title placeholder text word count (and wrapped lines on the render). Threshold: flag titles of 1-3 words with no verb, and titles over 2 rendered lines. Source: Alley et al. 2006; Garner & Alley 2013. Grade: moderate-weak. Off by default; verb detection is brittle, so flag only on word count (for example fewer than 4 words) plus the 2-line cap.
3. **Reading time vs. text** (slide-reading-time). Measures: words / 238 wpm per slide, reported in seconds (optionally against slide transition timings if present). Threshold: over about 30-40 s of silent reading per slide for decks meant to be presented; make the budget configurable. Source: Brysbaert 2019. Grade: moderate for the rate; the budget is a design choice. A cleaner replacement for OVS203's raw word count.
4. **Label contiguity** (label-near-graphic). Measures: for a picture/chart with an associated legend or caption text box, centre-to-centre distance relative to slide width; flag legends far from the graphic when direct labels are possible. Threshold: unevidenced; use a relative distance (for example over 30% of slide width). Source: Ginns 2006 (meta-analysis of 50 studies; benefit of reducing spatial split attention, strongest for complex material, per abstract). Grade: strong principle, weak measurement validity. Low prevalence in Kosslyn's sample (1.4%), so low yield.
5. **Section markers** (distinct-section-slide). Measures: decks over about 15 slides with no slide on a distinct layout marking section starts. Source: Kosslyn et al. 2012 Informative Change (prevalence/rationale only). Grade: weak. Optional.
6. **Short on-slide text next to visuals** (signaling by key words). Hard to measure reliably; skip unless emphasis markup (bold/colour on a minority of words) is wanted. Source: Schneider, Beege, Nebel & Rey (2018), Educational Research Review 23:1-24, doi:10.1016/j.edurev.2017.11.001: 103 studies, N = 12,201, signaling gives g = 0.53 (retention) and 0.33 (transfer). Grade: strong principle, poor lintability.

---

## Bibliography (all fetched; title, authors, year, venue confirmed)

- Adesope, O. O., & Nesbit, J. C. (2012). Verbal redundancy in multimedia learning environments: A meta-analysis. J. Educational Psychology 104(1), 250-263. doi:10.1037/a0026147. https://psycnet.apa.org/record/2011-25165-001 (abstract + full text via ResearchGate)
- Alley, M., Schreiber, M., Ramsdell, K., & Muffo, J. (2006). How the design of headlines in presentation slides affects audience retention. Technical Communication 53(2), 225-234. https://www.writing.engr.psu.edu/ae_headlines.pdf (full text read)
- Baker, J. P., Goodboy, A. K., Bowman, N. D., & Wright, A. A. (2018). Does teaching with PowerPoint increase students' learning? A meta-analysis. Computers & Education 126. https://www.sciencedirect.com/science/article/pii/S0360131518302070 (abstract read via the Savoy page's citing list)
- Brysbaert, M. (2019). How many words do we read per minute? A review and meta-analysis of reading rate. J. Memory and Language 109, 104047. doi:10.1016/j.jml.2019.104047. https://www.sciencedirect.com/science/article/abs/pii/S0749596X19300786
- Chaparro, B., Baker, J. R., Shaikh, A. D., Hull, S., & Brady, L. (2004). Reading online text: A comparison of four white space layouts. Usability News 6.1. https://researchinuserexperience.wordpress.com/2004/07/12/reading-online-text-a-comparison-of-four-white-space-layouts/ (and ERAU portfolio record)
- Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental storage capacity. Behavioral and Brain Sciences 24(1), 87-114. doi:10.1017/S0140525X01003922. https://psycnet.apa.org/record/2001-01387-002 (abstract: 3-5 chunk limit)
- Garner, J. K., & Alley, M. P. (2013). How the design of presentation slides affects audience comprehension: A case for the assertion-evidence approach. Int. J. Engineering Education 29(6). https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/ (abstract read)
- Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. Learning and Instruction 16(6), 511-525. doi:10.1016/j.learninstruc.2006.10.001 (abstract + full-text preview read)
- Kosslyn, S. M., Kievit, R. A., Russell, A. G., & Shephard, J. M. (2012). PowerPoint presentation flaws and failures: A psychological analysis. Frontiers in Psychology 3:230. doi:10.3389/fpsyg.2012.00230 (Study 1 full text read; Tables 1-3)
- Mayer, R. E., & Johnson, C. I. (2008). Revising the redundancy principle in multimedia learning. J. Educational Psychology 100(2), 380-386. doi:10.1037/0022-0663.100.2.380. https://eric.ed.gov/?id=EJ796353
- Miller, G. A. (1956). The magical number seven, plus or minus two. Psychological Review 63(2), 81-97. doi:10.1037/h0043158 (PsycNet abstract; PDF excerpt at labs.la.utexas.edu/gilden)
- Noetel, M., Griffith, S., Delaney, O., Harris, N. R., Sanders, T., Parker, P., del Pozo Cruz, B., & Lonsdale, C. (2021/2022). Multimedia design for learning: An overview of reviews with meta-meta-analysis. Review of Educational Research. doi:10.3102/00346543211052329 (abstract read)
- Rey, G. D., Beege, M., Nebel, S., Wirzberger, M., Schmitt, T. H., & Schneider, S. (2019). A meta-analysis of the segmenting effect. Educational Psychology Review 31, 389-419. doi:10.1007/s10648-018-9456-4
- Rosenholtz, R., Li, Y., & Nakano, L. (2007). Measuring visual clutter. Journal of Vision 7(2):17. doi:10.1167/7.2.17. https://pubmed.ncbi.nlm.nih.gov/18217832/
- Savoy, A., Proctor, R. W., & Salvendy, G. (2009). Information retention from PowerPoint and traditional lectures. Computers & Education 52(4), 858-867. doi:10.1016/j.compedu.2008.12.005
- Schneider, S., Beege, M., Nebel, S., & Rey, G. D. (2018). A meta-analysis of how signaling affects learning with media. Educational Research Review 23, 1-24. doi:10.1016/j.edurev.2017.11.001. https://www.learntechlib.org/p/204443/
- Van Overschelde, J. P., et al. (2005). A blank look in reading: the effect of blank space on the identification of letters and words during reading. Experimental Psychology 52(3), 213-223. https://pubmed.ncbi.nlm.nih.gov/16076069/ (PubMed lists "James P Van Overschelde et al.")

Dropped (could not verify): Mahar et al. 2009 (second-hand only, via Kosslyn); the ASEE "assertion-evidence slides lead to better comprehension of complex concepts" paper (authors not confirmed); web claims of "20% comprehension gain from white space" (unsourced blog); any 10/20/30 or 6x6 style source.
