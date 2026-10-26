# Regression tables, in-cell graphics, and missing-value symbols

Research round 2, 2026-10-26. Follows `best-practices.md` (same grades). **P** = primary source fetched and read this session (for long pages, only the part named). **S** = secondary summary or search-result snippet only. **U** = named but not fetched. Fetched through WebFetch, which summarizes pages with a small model, so quotes marked "quote" are the tool's quotation of the page, not my reading of a PDF, unless I say I extracted the PDF text (`pdftotext`).

## Bottom line

- **Regression tables:** the econ/social-science convention is coefficient with SE in parentheses on the row below, models in numbered columns, N and fit statistics in a bottom panel. Whether to print stars is the live dispute: AEA says no, ASA/JAMA/ICMJE push toward estimates with intervals, and Sociological Science and most software still allow up to two star levels. Statisticians (Gelman et al., Kastellec & Leoni, Healy & Moody) say coefficient plots usually beat tables for communication; tables remain right for exact values and archival record.
- **Sparklines and in-cell graphics:** there is a clear definition (Tufte) and clear practitioner guidance (Few), but little controlled evidence on tables specifically. The one lab experiment I found (a dissertation, n=275) favors sparklines for integrative tasks; the eye-tracking evidence is about sparklines in prose, not tables.
- **Missing values:** there is no universal symbol set. The UK Analysis Function, Eurostat, Statistics Canada, Census and BLS all differ. The consistent principles are: never leave a blank, never use a bare "NA", define every symbol, keep symbols out of numeric cells in machine-readable files, and use a separate notes column or sheet.

## 1. Regression and model-results tables

### 1.1 Layout

| # | Rule | Grade | Source |
|---|---|---|---|
| R1 | Put the standard error in parentheses on a row below the coefficient. | P | AER style guide ("Report the standard errors in parentheses"; the page does not say below vs beside) <https://www.aeaweb.org/journals/aer/style-guide>; Sociological Science: SEs "in a row below the corresponding coefficient estimate, not in a separate column" <https://sociologicalscience.com/guidelines-for-table-preparation/>; Jann 2005 calls SE or t in parentheses beneath the coefficient "common" in social science (PDF extracted) <https://ageconsearch.umn.edu/record/117522/files/sjart_st0085.pdf>; modelsummary default is the same <https://modelsummary.com/vignettes/modelsummary.html> |
| R2 | Report SEs, not t- or z-statistics. | P | Sociological Science (same URL). Jann describes t in parentheses as an equally common practice (P), so this is a journal choice, not a universal. |
| R3 | One model per numbered column, (1), (2), ...; do not repeat the same label in adjacent columns; at most about six model columns. | P | Sociological Science |
| R4 | Name panels "Panel A, Panel B". | P | AER style guide |
| R5 | Leading zero before the decimal point. | P | AER style guide |
| R6 | At most three digits after the decimal point; avoid exponent notation and entries like (0.000) by rescaling the variable. | P | Sociological Science |
| R7 | If N is identical across models, state it once in a note instead of repeating it. Be selective about which ancillary statistics you report. | P | Sociological Science |
| R8 | Bottom panel holds N, R2/fit statistics, and fixed-effect or control indicators. | S | The rows `gof_omit` and `gof_map` select in modelsummary (P for the mechanism, not for the advice); Jann's estout `stats()` option (P). No fetched source says which rows are required. The "fixed effects as Yes/No rows" convention is practice, not a documented rule (U). |
| R9 | Keep the covariate rows you interpret; for the exposure-outcome papers, show only the exposure estimate across models and describe other covariates in a note. | P | Westreich & Greenland 2013 (the "Table 2 fallacy": coefficients of covariates in one model are not total effects) <https://pmc.ncbi.nlm.nih.gov/articles/PMC3626058/> (summary of recommendations read, not the full paper) |

### 1.2 Stars, p-values, intervals

| # | Rule | Grade | Source |
|---|---|---|---|
| R10 | Do not use asterisks for significance. | P | AER: "Do not use asterisks to denote significance of estimation results." The search snippet says the AEJ journals and AEA Papers and Proceedings carry the same instruction; I fetched the P&P PDF and it did not contain it (its text mentions tables only in page limits), so the P&P claim is **U**. |
| R11 | If stars are used: right after the coefficient (not the SE), at most two levels, one character wide, and a note explaining thresholds. | P | Sociological Science |
| R12 | modelsummary default is no stars; `stars = TRUE` gives `+ p<0.1, * p<0.05, ** p<0.01, *** p<0.001` and adds a note automatically. | P | modelsummary vignette |
| R13 | Prefer estimates with intervals; avoid relying only on p-values. | P | ICMJE: "present them with appropriate indicators of measurement error or uncertainty (such as confidence intervals)"; "Avoid relying solely on statistical hypothesis testing, such as P values" <https://www.icmje.org/recommendations/browse/manuscript-preparation/preparing-for-submission.html> |
| R14 | Report p-values as P<.001 below .001, to three decimals between .001 and .01, to two decimals at .01 or above; never alone; state one- or two-sided. | P | JAMA Instructions for Authors <https://jamanetwork.com/journals/jama/pages/instructions-for-authors> (tool-extracted quotes) |
| R15 | Effects tables show treatment effect vs control with 95% CI. | P | JAMA (same page) |
| R16 | Conclusions should not rest only on a p-value crossing a threshold (ASA principle 3); a p-value does not measure effect size (principle 5). | P (press release only) | ASA press release listing the six principles, PDF extracted <https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf>. I did not read the statement itself (tandfonline returned 403), so wording of the principles is from the release. |
| R17 | Do not call results "statistically significant"; stop dichotomizing. | S | Wasserstein, Schirm & Lazar 2019 editorial and the Amrhein et al. Nature comment, known only through search snippets; the editorial page returned 403. |
| R18 | Stars blur statistical and economic significance and push readers to yes/no thinking. | P (blog) | Mason, "A modest proposal: No more *s" <https://jwmason.org/?p=430> |
| R19 | Tables of coefficients are hard to decipher quickly and "tend to foreground statistical significance over substantive magnitudes"; predicted values at chosen covariate levels are the simplest fix. | P (PDF extracted) | Healy & Moody 2014 <https://kieranhealy.org/files/papers/data-visualization.pdf> |

### 1.3 Table or coefficient plot?

- **Gelman, Pasarica & Dodhia 2002 (P, PDF extracted):** tables are best for reading off exact numbers; statistical papers usually care about comparisons, so graphs win. Literature review: tables for look-up, graphs for trends and comparisons; novices prefer tables, sophisticated subjects graphs; Meyer et al. (1997) found a table advantage for a tiny dataset. Their examples are simulation and inference tables, not regression tables as such.
- **Kastellec & Leoni 2007 (S):** abstract only. Regression graphs "emphasize point estimates and confidence intervals" and the authors convert published regression tables into graphs. Full text paywalled; two download attempts returned HTML.
- **Healy & Moody 2014 (P, passage read):** see R19.
- **Jann 2014, "Plotting regression coefficients and other estimates" (coefplot, Stata Journal 14(4): 708-737):** now read in full (Zotero G5XV9C7Z). It is a software article for Stata's `coefplot`; its introduction argues that graphs are easier to interpret than regression tables (tables are "well-suited as a look-up source for specific values"), that ropeladder plots give "an immediate and accurate impression of the statistical precision of results, much preferred over p-values and significance stars in regression tables," and cites Cleveland & McGill for position along a common scale. It gives no table-design rules and no evidence beyond citations (P). Jann 2005 (estout) is P for what estout can print.
- **modelsummary (P):** ships `modelplot` for coefficient plots but the vignette gives no advice on choosing between plot and table.
- **Practical reading:** a plot for the headline comparison, a table for the appendix and for readers who need exact values. This is my synthesis, not a quoted rule.

### 1.4 Table 1 (baseline characteristics) conventions

| # | Rule | Grade | Source |
|---|---|---|---|
| T1 | Randomized trials need a baseline table per group (CONSORT item 15). | P | CONSORT 2010 checklist page <https://pmc.ncbi.nlm.nih.gov/articles/PMC2844943/> and the CONSORT E&E item 15 text, now read (Moher et al. 2010, Zotero UNZREFL4): baseline data go in a table; give variability with mean and SD, or median and a centile range if skewed; "Standard errors and confidence intervals are not appropriate for describing variability"; testing baseline differences is "not necessarily wrong, just illogical." |
| T2 | No p-values in baseline tables; "there is no validity in conducting hypothesis tests regarding the distribution of baseline covariates between groups." Report clinically meaningful imbalance and adjust in the model. | P | JAMA Instructions for Authors |
| T3 | The decision to adjust for baseline covariates should not depend on whether baseline differences are significant. | P | CONSORT 2010 page (quoted from the explanation, item 16 cross-reference) |
| T4 | For observational or matched comparisons use standardized differences, which are not influenced by sample size; 0.10 is a proposed cutoff with no consensus. Austin's Table I (unmatched) reported p-values and standardized differences, Table II (matched) only standardized differences. | P | Austin 2009 <https://pmc.ncbi.nlm.nih.gov/articles/PMC3472075/> |
| T5 | Report frequencies as "No. (%)" with numerators and denominators; no decimals on percentages when n<100; include SD or IQR for continuous summaries. | P | JAMA Instructions for Authors |
| T6 | Report absolute and relative effects for binary outcomes. | P | CONSORT 2010 checklist item 17b |
| T7 | Explanatory material goes in table footnotes, not headings; give absolute numbers, not just derived percentages. | P | ICMJE |
| T8 | "Table 1 fallacy" as a named concept. | **U** | I searched for it and found only "Table 2 fallacy" (Westreich & Greenland). The "Table 1 fallacy" name is not something I could confirm; use the JAMA/CONSORT wording above instead. |
| T9 | STROBE item 14 (descriptive data) guidance: give mean and SD, or median and percentile range if skewed; ordered categories with few levels as numbers and proportions, not as continuous; by group; "inferential measures such as standard errors and confidence intervals should not be used to describe the variability of characteristics, and significance tests should be avoided in descriptive tables"; report amounts of missing data per variable; P values are not an appropriate criterion for choosing confounders. | P | STROBE E&E (Vandenbroucke et al. 2007, Zotero G5X7LSWW), items 14a, 14b, 16a; read 2026-10-26 |
| T10 | Outcome tables (CONSORT 17a): per-group summary plus the effect size for the contrast with a confidence interval; "a common error is the presentation of separate confidence intervals for the outcome in each group rather than for the treatment effect"; P values may accompany but not replace intervals; report all planned outcomes, not only the significant ones. STROBE 16a: unadjusted and adjusted estimates with precision, saying which confounders were adjusted for. | P | CONSORT E&E items 17a, 17b; STROBE E&E item 16a |

### 1.5 Software documentation

- **modelsummary (P):** SE in parentheses below the estimate; stars off by default; `statistic` takes any `get_estimates()` column, a glue string or NULL; `gof_omit` is a regex; `fmt` takes integer decimals or `fmt_decimal()` / `fmt_significant()`; no stated default digits in the text I read (the vignette was 100,889 characters and I read the first 100,000).
- **estout (Jann 2005, P):** `cells(b(star fmt(%9.3f)) t(par fmt(%9.2f)))` reproduces the social-science convention; star thresholds are configurable via `starlevels()`; stars can be detached into their own column (`nostardetach` option listed). That last option, combined with R1's "no separate column", is a software-vs-journal difference.
- **gt:** nothing read on regression tables; `gtsummary` was not fetched. **stargazer, texreg: U.**
- **APSA, Nature, Science, Sociological Science:** only Sociological Science fetched (P). APSA style, Nature table rules and the Nature reporting summary could not be read (Nature page redirected to a login; the reporting-summary PDF was binary). **U.**

## 2. Sparklines and in-cell graphics

### 2.1 Definitions and guidance

| # | Rule | Grade | Source |
|---|---|---|---|
| G1 | Sparkline = "datawords: data-intense, design-simple, word-sized graphics," "a small intense, simple, word-sized graphic with typographic resolution." | P | Tufte, Sparkline theory and practice <https://www.edwardtufte.com/notebook/sparkline-theory-and-practice-edward-tufte/> (the *Beautiful Evidence* book itself was not read; this is Tufte's site) |
| G2 | In tables, sparklines "improve the attention span of tables": a year of daily prices in about 14 letterspaces. | P | Tufte, same page |
| G3 | Use wordlike aspect ratios (examples about 5:1 to 300:1); stretch the horizontal until the profile looks neither spiky nor flat. | P | Tufte, same page |
| G4 | Sparklines need print-level resolution; Tufte says serious use "should be printed on paper" because screens run at about a tenth of paper's resolution. | P | Tufte, same page (dated claim; high-DPI screens weaken it, my comment) |
| G5 | Sparklines carry no magnitude information; add it by labeling first/last or min/max, or a light gray band for the usual range (Tufte's two methods). | P | Few, "Introducing Bandlines," PDF extracted <https://www.perceptualedge.com/articles/visual_business_intelligence/introducing_bandlines.pdf> |
| G6 | On dashboards encode magnitude visually, not as text, because reading is slower than scanning. Bandlines: three gray shades from lowest, 25th, 50th, 75th percentile, highest over a longer history than the sparkline window. | P | Few, bandlines (same) |
| G7 | Bullet graph: single featured measure (bar, about one third of the container's thickness), up to two comparative markers, two to five qualitative ranges, quantitative scale starting at zero; designed to replace gauges. If the scale does not start at zero, encode the measure as a dot or X, not a bar. | P | Few, Bullet Graph Design Specification (PDF extracted) <https://www.perceptualedge.com/articles/misc/Bullet_Graph_Design_Spec.pdf> |
| G8 | Sparklines show the pattern of change and exceptions, not magnitude comparisons or individual values; use a table with sparklines in a "past 12 months" column. | S | Search-result summary of Few's "Why Most Dashboards Fail" and a Bryan Pierce post; the originals were not fetched. |
| G9 | Sparklines should come with a way to drill down to the numbers. | S | A 2005 NJIT thesis seen through a search snippet only. |

### 2.2 Evidence on effectiveness

- **Meharia 2012, University of Kentucky PhD (P for the abstract only):** repeated-measures lab experiment, 275 subjects. Sparklines improved decision performance beyond a tabular format, reduced recency bias, and improved recall of facts and patterns, with greater benefit for integrative and spatial tasks than symbolic ones. No significant effect on confidence or decision time. Novice investors, financial reports; one dissertation, not peer reviewed. <https://uknowledge.uky.edu/busadmin_etds/1>. No DOI.
- **Goffin et al. 2014, TVCG 20(12): 2291-2300 (P, PDF extracted, introduction and abstract only):** design space for word-scale graphics in or near text; about placement and readability disruption, not table cells. The 2018 eye-tracking poster (3.19% of reading time on sparklines; n=296) is **S**, from a search snippet.
- **Heer, Kong & Agrawala 2009, CHI (S):** estimation accuracy as chart height shrinks, line charts vs horizon graphs; the bearing on sparkline size is that accuracy has a floor size. Abstract paraphrase only (IDL page); the PDF was not read.
- **No controlled study found** comparing numbers, bars and sparklines inside the same table cells, or measuring conditional-formatting heat shading against plain numbers. State that as a gap, not as "no benefit".

### 2.3 Shaded tables, data bars, Table Lens, Bertin matrices

- **Table Lens (Rao & Card, CHI '94, DOI 10.1145/191666.191776, verified on Crossref):** focus+context table with bars replacing numbers in compressed rows. **U for content**: the PDF I found was a different paper (Ahlberg & Shneiderman's FilmFinder); the search snippet says only that it merges symbolic and graphical views of a table.
- **Perin, Dragicevic & Fekete 2014 (P, PDF extracted, related-work section read):** Table Lens, FOCUS and Tableplot are described as tabular-visualization systems that lack grouping, annotation and export, "making them inappropriate for communication." Spreadsheets support conditional formatting for cell encoding, "although Bertin strongly argues against the use of colors to encode numerical and ordinal values, since colors have no natural order." Bertifier, the authors' tool, uses cell encodings (color or bars).
- **Heatmap and conditional-format advice:** from this source, prefer bar length or a single-hue ordered ramp over arbitrary hues. The first half is my inference from Bertin's objection; I did not find a source that tests it. Koschat (already in `best-practices.md`, P in part) recommends light hues over gray.
- **Evidence summary (S/U):** The case for bars in cells comes from Table Lens/LineUp-style design papers and practitioner texts, not from controlled comparisons I could read. LineUp was not found by arXiv search; **U**.

### 2.4 Implementations

| Tool | What I read | Grade |
|---|---|---|
| great_tables `fmt_nanoplot()` | Plot types `line` (default), `bar`, `boxplot`; `missing_vals` = `gap` (default), `marker`, `zero`, `remove`; docs call it "still experimental." <https://posit-dev.github.io/great-tables/reference/GT.fmt_nanoplot.html> | P |
| gt (R) `fmt_nanoplot`, `gt_plt_sparkline` | Both URLs returned 404; function exists in my memory, not verified here. | U |
| reactable | Examples page lists "Conditional Styling" (color by sign, threshold row styling), "Embedding HTML widgets" (the `sparkline` package for bar, box and line sparklines). A data-bars example was not in the portion fetched, though it exists in my memory. <https://glin.github.io/reactable/articles/examples.html> | P (partial) |
| Excel sparklines, data bars, color scales | Not fetched. | U |

Design implication from `fmt_nanoplot`: the missing-value default of `gap` is the right behavior (not `zero`), which agrees with section 3 below.

## 3. Missing, suppressed, zero and not-applicable values

### 3.1 What each publisher does

| Meaning | UK Analysis Function (P) | Eurostat (P) | Statistics Canada (P) | US Census ACS (P) | BLS (P) |
|---|---|---|---|---|---|
| True zero | "0" only for a true zero | `0` | (use 0) | not stated | not stated |
| Rounds to zero but is not zero | `[low]` (use `[k]` for sensitive data; `[high]` for percentages rounding to 100) | `0n` | `0s` | not stated | not stated |
| Not available | `[x]` | `:` | `..` (specific period) and `.` (never published) | `(X)` "not applicable or not available" | `-` "Data not available" |
| Not applicable | `[z]` | `-` (or `:z`) | `...` | `(X)` (same as above) | not stated |
| Suppressed, confidential | `[c]` | `:c` | `x` (Statistics Act); `F` too unreliable to publish | `N` (cannot display) | not stated |
| Low reliability | `[u]` (numbered `u1`, `u2`) | `u` | `E` use with caution | not stated | not stated |
| Estimated / provisional / revised | `[e]`, `[p]`, `[r]` | `e`, `p` | `p`, `r` | not stated | `(p)` seen via a search summary only |
| Break in series | `[b]` | `|` or `b` | not stated | not stated | not stated |

Sources: <https://analysisfunction.civilservice.gov.uk/policy-store/symbols-in-tables-definitions-and-help/> ; <https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Tutorial:Symbols_and_abbreviations> ; <https://www.statcan.gc.ca/en/concepts/definitions/guide-symbol> ; <https://www.census.gov/data/developers/data-sets/acs-1year/data-notes.html> ; <https://www.bls.gov/news.release/empsit.t08.htm> . The Census ACS page also gives numeric placeholders for API output (for example -888888888 for (X), -666666666 for "-"), which is a cautionary example of encoding symbols as sentinel numbers.

### 3.2 Rules

| # | Rule | Grade | Source |
|---|---|---|---|
| M1 | Put every shorthand marker in square brackets, explain every marker, ideally above the table; in spreadsheets in column A. | P | Analysis Function symbols page |
| M2 | Do not use asterisks, daggers or similar for shorthand: hard to see, hard for screen readers. | P | Analysis Function |
| M3 | Do not use "NA": it could mean not applicable or not available. Eurostat: "Never use NA or ND, or other variations to indicate data not available." | P | Analysis Function; Eurostat tutorial |
| M4 | A "0" means a true zero only. | P | Analysis Function |
| M5 | Never leave cells empty without explanation. Blanks are acceptable in spreadsheets only for a single reason, with correct markup and a note above the table. | P | Analysis Function symbols; Analysis Function spreadsheet guidance <https://analysisfunction.civilservice.gov.uk/policy-store/releasing-statistics-in-spreadsheets/> |
| M6 | In spreadsheets never place shorthand in data cells; a marker can cause the value to be skipped in a column sum. Use a notes column on the right listing each marker and the cells it applies to (for example "[x] applies to B10, C10 and D10"). | P | Analysis Function symbols page; spreadsheet guidance (text in data cells is ignored when summing; put markers in titles, headings, row labels, or a notes column) |
| M7 | Put detailed notes in a dedicated Notes worksheet with its own marked-up table. | P | Spreadsheet guidance |
| M8 | One table per worksheet; no merged or split cells; every column has a unique header. | P | Spreadsheet guidance |
| M9 | Unit symbols (£, %) may sit in data cells; "per cent" is more accessible than "%". | P | Analysis Function symbols |
| M10 | Data withheld for confidentiality should not be inferable by subtraction; use secondary suppression or rounding. | P (one agency) | FCDO statement: primary suppression, secondary suppression "so that the suppressed values cannot be calculated through subtraction", rounding to add uncertainty. It gives no thresholds and no display symbol. <https://www.gov.uk/government/publications/fcdo-statistics-statement-on-disclosure-control/fcdo-statistics-statement-on-disclosure-control> |
| M11 | Primary suppression rules: minimum frequency, (n,k) dominance, p%-rule; secondary methods: hypercube, optimal, modular. Threshold of 3 for UK DfE counts. | S | Search-result summaries of CSO Ireland tabular SDC guidance and DfE confidentiality policy; neither fetched. |
| M12 | Statistics Canada: `x` is reserved for suppression under the Statistics Act and "can't be used for any other purpose or replaced by another symbol." | P | StatCan symbols page |
| M13 | Eurostat's `c` flag is valid only together with `:`; flags `e`, `f`, `p` attach only to a value. Since January 2025 confidentiality is a separate code list (`C`, `N`, `P`) from observation status. | P for the pairing rules; S for the 2025 change (search snippet) | Eurostat tutorial; search summary of Eurostat flags |
| M14 | Footnote markers go in titles, column headings, or row labels, not in data cells (already in `best-practices.md` rule 16). | P | Analysis Function |

### 3.3 Machine readability

- **Tidy data (P, PDF extracted):** each variable a column, each observation a row, each type of observational unit a table (Wickham 2014, *J. Stat. Softw.* 59(10)). Wickham separates a missing value that "represents an observation that should have been made, but wasn't" (keep it) from structural missing values (can be dropped), and shows missing-value markers in a real dataset. <https://vita.had.co.nz/papers/tidy-data.pdf>
- **CSVW primer (P):** declare missing-value strings with the column `null` property so they are not errors; without `null` the property is omitted from the output; the datatype defaults to string; `required` forbids nulls. Cell-level notes use the `notes` property with Web Annotation and RFC 7111 cell fragments (for example `countries.csv#cell=3,4`). It does not define a status flag for why a value is missing. <https://www.w3.org/TR/tabular-data-primer/> (first 100,000 of 143,308 characters read).
- **Consequence for the design:** a numeric column plus a parallel status column (`value`, `status`, with codes like zero / suppressed / not-available / not-applicable) is the lossless machine-readable form. This is my synthesis; Analysis Function's notes-column approach is the closest published equivalent, and CSVW `null` can only express one meaning per column unless you use an array.
- **gt (P):** `sub_missing()` default `missing_text` is `"---"` (an em dash). That default conflicts with M3-style guidance, because a bare dash is ambiguous (Eurostat uses `-` for not applicable, the BLS uses it for not available, Census ACS uses it for "no sample observations"). <https://gt.rstudio.com/reference/sub_missing.html>
- **Ethnicity Facts and Figures (S):** bans empty cells, uses `!` for withheld, `?` for small sample, `-` for not collected. Search snippet only.

## 4. Number formatting (additions to best-practices.md)

`best-practices.md` already covers right-aligned numbers, same precision per column, leading zero, thousands separators, rounding and effective digits, and units once. New points only:

| # | Rule | Grade | Source |
|---|---|---|---|
| N1 | Use tabular (fixed-width) figures so decimal points align: `font-variant-numeric: tabular-nums`, OpenType `tnum`, with `text-align: right`. | P | MDN <https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric> (the first 100,000 characters read) |
| N2 | A true minus sign (U+2212) rather than a hyphen for negatives. | U | Butterick says only that "an en dash makes an acceptable minus sign in spreadsheets or mathematical expressions" and does not discuss negative numbers or U+2212 <https://practicaltypography.com/hyphens-and-dashes.html>. jrviz's rule is in `chart-defaults.md` (not re-checked). I have no fetched external source for U+2212. |
| N3 | Percentage points for the difference of two percentages; percent change for a ratio. Writing out both values ("from 50% to 75%") is the clearest when unsure. | S | Journalism tip sheets and a university style guide via search summaries; no statistical agency style guide fetched. The Analysis Function tables page does not address it (P for the absence). |
| N4 | Negative numbers and minus sign: the Analysis Function tables page does not address them. | P (absence) | Analysis Function tables page |
| N5 | Percentages with no decimals when n<100. | P | JAMA |
| N6 | Rounding totals will not always sum; rounded counts need a note. | P | Analysis Function (already in `best-practices.md`) |
| N7 | Locale (decimal comma vs point; thousands separators) and significant-figure helpers: modelsummary `fmt_significant()` exists; locale support in gt, great_tables and Intl/CLDR not fetched. | U | |

## Where sources disagree

1. **Stars.** AER: none. Sociological Science: permitted, at most two levels, next to the coefficient. Analysis Function: use `[s]`, `[ss]`, `[sss]` letter markers for significance, not asterisks (P). modelsummary: off by default but offers four levels (`+ * ** ***`). ASA, ICMJE, JAMA push toward intervals, and JAMA still prints P values. There is no consensus beyond "if you use them, define them, and prefer intervals."
2. **SE vs t-statistic in parentheses.** Sociological Science says SEs; Jann describes both as common. AEA says SEs.
3. **SE below vs beside.** Sociological Science explicitly says below, not in a separate column. Jann's estout can produce a separate column. The AER guide does not specify below vs beside.
4. **Tables vs graphs.** Gelman et al., Kastellec & Leoni, Healy & Moody favor graphs for comparisons; Gelman et al. concede tables for look-up and cite studies with table advantages (Meyer et al. 1997). Cook & Teo (in `best-practices.md`) found graphs faster, equal accuracy for postgraduates.
5. **Digits.** Sociological Science: at most three decimals; JAMA: P to two or three decimals by size; modelsummary examples: three; Ehrenberg (already noted): two effective digits. Not reconcilable, because the audiences differ.
6. **Dash.** gt defaults to an em dash for missing; Analysis Function recommends against symbol ambiguity; Eurostat uses `-` for not applicable; BLS uses `-` for not available; Census ACS uses `-` for no sample. The same glyph means three different things across agencies.
7. **Suppression symbol.** `x` means "not available" (Analysis Function), "suppressed for confidentiality" (Statistics Canada), nothing in Eurostat (`c` and `:` are used). `c` is confidential in the UK and Eurostat; `C` after 2025 in Eurostat. Anyone mixing sources must remap symbols.
8. **Colour encoding.** Bertin argues against colour for numerical or ordinal values (as quoted by Perin et al.); spreadsheets and Tableau routinely apply colour scales; Few's bandlines use shades of one hue, which is consistent with ordered lightness, not with hue.
9. **Sparkline medium.** Tufte says paper; Few designs for dashboards. Both are P on their own pages.
10. **The "Table 1" tests.** Austin's Table I reports p-values alongside standardized differences for the unmatched cohort; JAMA says baseline tables should not include P values. Austin is about observational propensity-score matching, JAMA is about trials, so the sources may not conflict.

## Not read or not verified

- Kastellec & Leoni 2007 full text (abstract only; paywall). Cook & Teo (previous round).
- Rao & Card 1994 full text; Table Lens evaluation. LineUp. Heer et al. 2009 PDF.
- Tufte, *Beautiful Evidence* (book); Few, *Show Me the Numbers* and "Why Most Dashboards Fail" originals; Perceptual Edge sparkline newsletters.
- ASA statement itself (only the press release); Wasserstein et al. 2019 (403); Amrhein et al. Nature comment (snippet only).
- stargazer, texreg, gtsummary, gt regression-table docs.
- APSA, Nature, Science table rules; Nature reporting summary (binary); the AEA Papers and Proceedings PDF (read, no table rule found).
- Table 2 fallacy full paper (summary only; Zotero RHGTY4IS has no PDF yet). CONSORT E&E and STROBE E&E: items 14-17 read; the rest of both documents not read.
- Eurostat flags dissemination page (the 2025 change is from a search snippet). Census economic-programs symbols `D`, `S` (search snippet). BLS `(p)`. ONS's own symbols page (Analysis Function is the successor and was read).
- CSO Ireland and DfE disclosure documents; UNECE/Eurostat SDC handbook.
- gt (R) nanoplot / sparkline pages (404); reactable data bars.
- Locale and significant-figure sources for section 4 (N7); true minus (N2).
- Excel sparkline/data-bar documentation.

## Bibliography

DOIs verified on Crossref this session (title, first author and year matched). "Read" says how much I read.

- Gelman, A., Pasarica, C. & Dodhia, R. (2002). Let's practice what we preach. *The American Statistician* 56(2). doi:10.1198/000313002317572790. Read (PDF).
- Kastellec, J. P. & Leoni, E. L. (2007). Using graphs instead of tables in political science. *Perspectives on Politics* 5(4). doi:10.1017/S1537592707072209. Abstract only.
- Healy, K. & Moody, J. (2014). Data visualization in sociology. *Annual Review of Sociology* 40. doi:10.1146/annurev-soc-071312-145551. Read the passage on coefficient tables (PDF).
- Jann, B. (2005). Making regression tables from stored estimates. *Stata Journal* 5(3). doi:10.1177/1536867X0500500302. Read in part (PDF).
- Jann, B. (2007). Making regression tables simplified. *Stata Journal* 7(2). doi:10.1177/1536867X0700700207. Not read.
- Jann, B. (2014). Plotting regression coefficients and other estimates. *Stata Journal* 14(4): 708-737. doi:10.1177/1536867X1401400402. Not read.
- Westreich, D. & Greenland, S. (2013). The Table 2 fallacy. *American Journal of Epidemiology* 177(4). doi:10.1093/aje/kws412. Summary of recommendations only.
- Austin, P. C. (2009). Balance diagnostics for comparing the distribution of baseline covariates between treatment groups in propensity-score matched samples. *Statistics in Medicine* 28(25). doi:10.1002/sim.3697. Read in part (PMC).
- Wasserstein, R. L. & Lazar, N. A. (2016). The ASA statement on p-values. *The American Statistician*. doi:10.1080/00031305.2016.1154108. Press release only.
- Wasserstein, R. L., Schirm, A. L. & Lazar, N. A. (2019). Moving to a world beyond "p < 0.05". *The American Statistician*. doi:10.1080/00031305.2019.1583913. Not read.
- Amrhein, V., Greenland, S. & McShane, B. (2019). Scientists rise up against statistical significance. *Nature*. doi:10.1038/d41586-019-00857-9. Not read.
- Moher, D. et al. (2010). CONSORT 2010 explanation and elaboration. *BMJ* 340. doi:10.1136/bmj.c869. Items 15, 17a and 17b read in the E&E text (Zotero UNZREFL4).
- Vandenbroucke, J. P. et al. (2007). STROBE explanation and elaboration. *PLoS Medicine* 4(10). doi:10.1371/journal.pmed.0040297. Items 14 and 16 read (Zotero G5X7LSWW).
- Cook, A. R. & Teo, S. W. L. (2011). The communicability of graphical alternatives to tabular displays of statistical simulation studies. *PLoS ONE* 6(11): e27974. doi:10.1371/journal.pone.0027974. Resolves the author names and title that `best-practices.md` marked as missing.
- Koschat, M. A. (2005). A case for simple tables. *The American Statistician* 59(1). doi:10.1198/000313005X21429. (From round 1.)
- Rao, R. & Card, S. K. (1994). The table lens. *CHI '94*. doi:10.1145/191666.191776. Not read.
- Perin, C., Dragicevic, P. & Fekete, J.-D. (2014). Revisiting Bertin matrices. *IEEE TVCG* 20(12): 2082-2091. doi:10.1109/tvcg.2014.2346279. Read in part (PDF).
- Goffin, P., Willett, W., Fekete, J.-D. & Isenberg, P. (2014). Exploring the placement and design of word-scale visualizations. *IEEE TVCG* 20(12): 2291-2300. doi:10.1109/TVCG.2014.2346435. Read in part (PDF).
- Heer, J., Kong, N. & Agrawala, M. (2009). Sizing the horizon. *CHI '09*. doi:10.1145/1518701.1518897. Abstract paraphrase only.
- Wickham, H. (2014). Tidy data. *Journal of Statistical Software* 59(10). doi:10.18637/jss.v059.i10. Read in part (PDF).

No DOI (web sources, all fetched unless noted): AER style guide; Sociological Science table guidelines; ICMJE recommendations; JAMA Instructions for Authors; modelsummary vignette; Tufte, Sparkline theory and practice; Few, Bullet Graph Design Specification and Introducing Bandlines; Meharia (2012) dissertation, University of Kentucky (abstract); GOV.UK Analysis Function symbols, spreadsheets and tables pages; Statistics Canada standard table symbols; Eurostat Statistics Explained symbols tutorial; US Census ACS data notes; BLS Employment Situation Table A-8; FCDO disclosure control statement; W3C CSVW primer; MDN `font-variant-numeric`; Butterick, Hyphens and dashes; gt `sub_missing`; great_tables `fmt_nanoplot`; reactable examples; Mason, "A modest proposal: No more *s".
