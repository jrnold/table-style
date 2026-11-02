# Reading notes: Schwabish 2020, Wainer 1997, Wainer 1992 (read in full)

Written 2026-10-26. This supersedes the "not obtained" status in `reading-schwabish-wainer-koschat.md`; the PDFs are now in Zotero and were read through `zotero-cli read`. Page numbers are journal pages.

  | Paper                                                                                | Zotero                  | Pages read |
  | ------------------------------------------------------------------------------------ | ----------------------- | ---------- |
  | Schwabish (2020), *J. Benefit-Cost Analysis* 11(2): 151-178, doi:10.1017/bca.2020.11 | 699VV5XS (PDF RFSUAE7P) | all 28     |
  | Wainer (1997), *JEBS* 22(1): 1-30                                                    | 5XM8759A (PDF D3XUYHLP) | all 31     |
  | Wainer (1992), *Educational Researcher* 21(1): 14-23                                 | JJSGMCQF (PDF HRDUNXWS) | all 10     |

Extraction was clean for prose. Table cells in the NAEP tables (Wainer 1997, Tables 5 and 10) and the Schwabish redesign tables are garbled in the text layer; I relied on the prose describing them, not the cell values.

## What kind of evidence these are

None of the three tests anything. Schwabish redesigns six published tables by taste and states "there is no 'right' or 'wrong' approach, just different ways of making improvements" (p. 164). Wainer 1997 says of his rounded table that "it awaits empirical verification whether this is easier than before revision, but my intuition (and my twelve-year-old son) certainly suggests so" (p. 6). Wainer 1992 is the same argument in short form. The only empirical citation in either Wainer paper is a small study of 3rd to 5th graders on graphicacy (Wainer 1980), and Hambleton & Slater 1995 (cited, not read): in a survey of education policymakers, compound tables were the most frequently misunderstood NAEP display, and more than half of the education professionals answered a simple extraction question incorrectly (Wainer 1997, p. 21). So grade these P for what the authors say, not for whether it is true.

## Schwabish 2020

### Scope and framing

- Aimed at JBCA authors. Across about 200 JBCA articles since 2010 there were over 750 tables and 300 figures; articles with a table averaged 4.6 tables, those with a graph averaged 2.9 graphs (p. 152).
- Tables are for "the exact values of your data or estimates." They are "not the best solution if you want to show a lot of data or if you want to show the data in a compact space" (pp. 151-152).
- Before making any visual, decide whether it is needed and who reads it (p. 151).
- Anatomy (pp. 152-154): title, subtitle, stub/column heads, rules, borders, columns/rows/cells, spanner head and rule, gridlines, footer (totals row), sources and notes.
- Title: "concise, active," and states the conclusion, e.g. "A one-year increase in work experience increases annual earnings 2.8 percent" instead of "Regression Results." Subtitle carries units or a secondary point. Left-align title and subtitle with the table so they form a grid (p. 153).
- Sources then notes (MLA order) is mentioned as one convention (p. 154). He does not require it.

### The ten guidelines, as he states them (pp. 155-162)

1. **Offset the heads from the body**: boldface or a line so heads read as labels, not data.
2. **Subtle dividers, not heavy gridlines.** Total or average columns can be set apart with light shading, bold, or a subtle break.
3. **Right-align numbers and heads**, along the decimal; add zeros to keep alignment. Use fonts with lining figures, not oldstyle figures (his examples: Georgia drops digits below the baseline; Karla and Cabin misalign commas and decimal points). Check that numerals are the same width.
4. **Left-align text and heads.**
5. **Select the appropriate level of precision**: five decimals is rarely necessary and "suggest[s] a level of precision not supported by the data," but "don't use too few digits, either": per-capita GDP growth as whole numbers "masks important variation across countries."
6. **Guide the reader with space between rows and columns.** More space between columns than rows pulls the eye down; more between rows than columns pulls it across. "Use spacing strategically to match the order you want your reader to take."
7. **Remove unit repetition**: define units in the title or column head, or put the symbol in the first row only (aligned on the decimal).
8. **Highlight outliers** with bold or shading, for readers who need only the important values.
9. **Group similar data and increase white space**: group repeated labels (regions), use spanner heads and rules. Web caveat: images of tables cannot be copied or read by screen readers, and spanner heads may need to be dropped depending on tooling (p. 159).
10. **Add visualizations when appropriate**: bar charts or up/down triangle icons per row, heatmaps, sparklines.

### What he says about the later examples (pp. 164-176)

- Basic table (VSL by country): drop dollar signs except the first row, remove the internal grid, right-align numbers and heads, keep the authors' shading/bold that marks where future income exceeds VSL (p. 164).
- Regression table: asterisks push coefficients left, so "right-align all the numbers" with space for asterisks and closing parentheses to the right so decimals line up; a little white space separates the coefficient block from N and R-squared, which "lets us get away with not aligning" those numbers (p. 166).
- Heatmaps: two uses. (a) A table of quantiles where "which approach is better depends on the context": diverging scale centred on the median (9.9) or on zero, with or without the numbers in the cells (p. 168). (b) A table of signs of difference-in-differences results: replace the words "Negative"/"Positive" with colour and keep asterisks for significance; he credits the authors for not printing every point estimate; avoid red-green (about 10 percent of readers have colour vision deficiency) (pp. 169-170).
- Bar chart in the table: keep all numbers, align on the decimal, add a small bar chart (p. 171). For a literature-review table sorted alphabetically by author ("the least useful way"), sort by country then by value and replace the elasticity-range column with a span chart; "this approach shows all of the information in the original table" (pp. 171-174).
- Table to graph: a regression table of three models by five quantiles is converted to a grouped bar chart with standard-error bars, then a Cleveland dot plot. He flags that bars with error bars invite "within-the-bar" bias (Correll & Gleicher 2014, cited not read) and that other uncertainty displays may be better (Hullman et al. 2015, cited not read) (pp. 175-176). He says the dot plot has less ink but makes changes across the distribution harder to see.
- Typesetting caveat: journal typesetters and copyeditors often make formatting decisions "against best practices" that make the tables worse than the authors' original (p. 164).

## Wainer 1997

### Purpose and the four rules

Wainer begins with purpose: "Any discussion of data display in the abstract is pointless" (p. 3). A display can serve exploration, communication, storage or decoration; set a hierarchy and "not try to do too much," because communication and archival rules "are often antithetical" (p. 4). He argues the archival purpose is anachronistic because data are stored electronically, and "tables are for communication, not archiving" (p. 4, n. 3). He credits Walker & Durost (1936), Ehrenberg (1977), Clark (1987) and his own 1992 and 1993 papers. The four rules (pp. 4-10):

- **Rule I. Round, a lot.** Three reasons: people cannot easily take in more than two digits; more than two digits are almost never statistically justified; and we almost never care. The statistical argument is that the standard error of most statistics scales as 1 over the square root of n, so to report a correlation as .25 and be sure the second digit is 5 and not 4 or 6 needs a standard error below .005, which needs n of about 40,000. He calls this a "pretty good general rule" with pathological exceptions, such as a Cauchy sample mean (n. 2). Examples: the school budget of $27,329,681, Australian male life expectancy 67.14 (the 4 is about 4 days), and an eight-digit regression equation from a court report (n is the number of states, so one digit at most; rounded, DIAC = .9 FIAC, and rounded again, "about as many dispositions as filings"). Objection and reply (n. 3): intermediate rounding propagates error, but tables are for communication; footnote that unrounded values are available from the author.
- **Rule II. Order rows and columns sensibly.** "Alphabetical order is almost never the best way to go." Three orderings: by size ("we look most carefully at what is on top"; ordering by one aspect often orders by a hidden variable), naturally (time past to future), and by interest (put compared rows or columns adjacent).
- **Rule III. ALL is different and important.** Row and column summaries give "a measure of usualness"; use a mean or "more often a median," visually different and spatially apart.
- **Rule IV. Add spacing to aid perception.** Space rows or columns to match clustering, using gaps in the sorted values (Wainer & Schacht 1978, "Gapping," inverse logistic weights so a gap in the middle counts more than the same gap in a tail; n. 5).

### Further guidance from the NAEP redesigns

- **Highlight unusual entries.** Fit an additive (row plus column) model and highlight residuals larger than 2 times the root mean squared residual: bold, boxed, shaded if high, unshaded if low, with a plus or minus sign appended so direction survives without colour (pp. 18, 25-26).
- **Standard errors.** The original NAEP table printed a standard error in parentheses next to every cell. Wainer separates them into their own columns, then replaces them with three conservative column-level numbers: the maximum standard error of a difference, a "40 Bonferroni" multiple (3.2 times the first) and an "820 Bonferroni" multiple (4.0 times), and puts individual standard errors in a separate table available on request (pp. 17-18, 21). He admits the maximum "may be too conservative," proposes shrinkage or a root mean square of the standard errors as alternatives, and says the choice is "a bit afield from our purpose" (n. 6). Flag: the Bonferroni multiples are his; I did not check the arithmetic.
- **Split unrelated variables.** Proficiency scores and percentage distributions were in one table; he separates them and puts the two tables on facing pages: "the benefits associated with housing both of these variables within the same table are too few to offset the increases in perceptual complexity" (p. 18). He drops the regional rows because they come from a different survey with larger standard errors (p. 14).
- **Locator index.** If rows are ordered by data, number them and give a small alphabetical locator table mapping names to row numbers (Table 9), so finding a particular state is not lost (pp. 21-22). Alphabetical order "has only one thing going for it: it makes locating a specific state easier."
- **Compound tables.** Tables that stack several dependent variables are "very hard to understand"; he splits Table 10 into a two-way table with row and column means and effects (Table 11). Rationale from Bertin: reading has two phases, identifying the components, then the relations; the four rules help the second, but a compound table makes the first hard. "Comprehension is aided by keeping the components of data simple and presenting tables paired" unless simultaneous multidimensional presentation is critical (p. 24).
- **Graphs for some questions.** Redrawing with a small plot of mean proficiency by parental education (Fig. 1) and a state comparison (Fig. 2) answers questions the table cannot (Fig. 2 contradicts the hypothesis that state differences are due to parental education). Fig. 3 is a graph of the battery table. His rule: "elementary-level questions are best answered with a table, intermediate- and overall-level questions may be easier with a graph. However... well prepared tables can be useful at higher levels" (p. 28).
- **Bertin's three question levels** (his revision): elementary (extract a value), intermediate (trends in parts of the data), overall (deep structure, groupings, comparing trends). Level does not imply empirical difficulty (p. 26).
- **Judgment still required.** "While the rules are objective and as such can be applied through a completely automatic procedure, human judgment and wisdom are still required"; decide the likely uses first and include only data that serve them (p. 29).
- **Software.** Spreadsheets for control of fonts, borders and ordering and for the calculations (row/column effects, gaps); he doubts special-purpose table software "measure[s] up" (p. 28).

### What differs from Ehrenberg and from Wainer 1992

- Ehrenberg's rule 3 puts comparisons down columns; Wainer 1997 does not state that rule. His four rules are Ehrenberg's (a) to (d) as he lists them on p. 4: rounding, ordering and grouping, summary statistics, spacing.
- Wainer 1997 deliberately spaces rows by gaps in the data. Ehrenberg's rule 5 warns that wide spacing spreads columns apart. These are about different spacing (between rows grouped by data gaps versus uniform wide spacing between columns), so they do not directly conflict, but both are untested.

## Wainer 1992

- Three parts: three historical cases where a display produced a discovery (Snow's cholera map, Wald's bullet-hole drawings, Zabell's analysis of the Bills of Mortality); the three levels of questions (Bertin, glossed with Peirce's firstness/secondness/thirdness) used to measure "graphicacy"; and three table rules.
- The three table rules are the same as the first three of Wainer 1997: (1) order rows and columns sensibly (by size, naturally), (2) round "a lot" (the same three reasons and the same examples), (3) "ALL is different and important." Rule 3 uses medians in the example. Spacing by gaps and highlighting unusual entries appear as optional extras, "often useful techniques but... not as universally important as the three rules mentioned previously" (p. 21). So the "four guidelines" of 1997 are three plus spacing, and spacing is promoted only in 1997.
- The worked example is Census *Social Indicators III* Table 5/19, accidental deaths by country (Tables 1 to 5): reorder by total, drop uninformative columns, round to integers, add column medians, space by gaps in total rate, highlight unusual entries (US homicide rate about ten times the others, Canada and Austria transport, US and Canada natural factors). The text says the rounding effect is "modest" because the original had only one extra digit.
- A rule not in 1997: "We are almost never interested in 'Austria First.'" (alphabetical order).
- Graph points that are not about tables: double y-axis graphs are "misleading" and should be "expunged" (Forbes SAT and spending example, Figs. 6-7: rescaling the two axes reverses the story); "if a graph is properly drawn, most commonly asked questions are easily answered" so testing comprehension of flawed displays measures the wrong thing. Not table design; recorded for the jrviz side.
- His own note on source of the rules: "The display rules that I report owe much to Andrew Ehrenberg's (1977) advice, although he should certainly not be held responsible for where I have taken them." He also says the rules "differ from what are often held to be the standards in scientific publications" and that APA standards frown on extra spacing (p. 22).

## Points that correct or qualify `best-practices.md`

1. **Schwabish rule 10 is not "use a visualization instead for a large table."** The R-bloggers summary I had was wrong (S). His rule 10 is "add visualizations when appropriate" and he says in Section IV that he is not proposing "that tables be completely replaced with charts; instead, these examples show how to add more visual content to your tables" (p. 171). Only the regression-table example (pp. 175-176) replaces a table with a chart. In the table-or-chart section, the "Schwabish (S)" line should read: tables are for exact values and are poor for large datasets or compact display (P, p. 152); where a table must stay, he adds bars, icons, heatmaps or sparklines.
2. **Upgrade Schwabish from S to P** on rules 1, 6, 9, 10, 11 and 12 in `best-practices.md`. Corrections within them:
   - Units: he allows the first row only or the title/column head (p. 158): matches rule 6.
   - Rule 12 "Schwabish: highlight outliers and headers" is right (his rules 1 and 8).
   - Rule 10 "white space groups rows" is partly different in Schwabish: his rule 6 is about directing the reading direction by whether row or column space is larger, and his rule 9 is about grouping repeated labels with spanners. Both are fine, but note the rule 6 version.
3. **Rule 8 (order rows) can now cite Wainer 1992 and 1997 as P**, with the three orderings (size, natural, interest) and the locator-index fix for the look-up cost. Schwabish independently calls alphabetical author order "the least useful way" (p. 171).
4. **Rule 7 (summaries)**: Wainer prefers a median, Ehrenberg's rule 2 allows averages; Wainer's own Tables 3 and 4 of the 1997 paper use means.
5. **Rule 3 (rounding)** gains a third standard: Wainer's statistical argument (SE proportional to 1 over root n) for two digits, which differs in kind from Ehrenberg's mental-arithmetic reason and Koschat's memory-span reason. Add the n. 3 exception: round for communication and make the unrounded data available.
6. **Rule 1 (alignment)**: Schwabish (P) adds lining figures and equal-width numerals as a font requirement, and decimal alignment with asterisks and closing parentheses hung to the right in regression tables.
7. **New rules the sources support that best-practices.md does not have:**
   - Table title states the conclusion (Schwabish; also GOV.UK headline title, already rule 13).
   - Do not mix unrelated variables or several dependent variables in one table; split and pair (Wainer 1997, from Bertin).
   - Do not print a standard error beside every number; give a conservative error term per column and put the full set elsewhere (Wainer 1997, Koschat's own hybrid differs: he adds an interval graphic). Treat as a regression-table question for the next pass; see `regression-sparklines-missing.md` section 1.2.
   - Highlight unusual entries from model residuals, with a sign so direction survives without colour (Wainer).
   - Fonts: lining figures, tabular widths (Schwabish).
8. **Disagreements to record:**
   - *Standard errors*: the usual regression-table convention (see `regression-sparklines-missing.md`) prints them in parentheses; Wainer 1997 removes them from the table; Koschat adds an interval plot; Schwabish keeps them and aligns them. No test.
   - *Sorting by data versus alphabetical*: Wainer and Schwabish say sort by data; GOV.UK allows alphabetical only when meaningful; Wainer himself concedes the cost to look-up and adds a locator index. This is the table-for-look-up versus table-for-pattern split again.
   - *Heatmaps*: Schwabish endorses converting a numeric table to a heatmap "when seeing general patterns is more important than exact values" (p. 161); this is the chart end of the table-or-chart spectrum, not a table rule.

## Not verified or not read

- Walker & Durost (1936), Clark (1987), Wainer (1993, "Tabular presentation," *Chance* 6: 52-56), Wainer & Schacht (1978) and Hambleton & Slater (1995): cited by Wainer 1997, not read.
- Cherdarchuk (2014, Dark Horse Analytics "Clear off the Table") and Hansen (1991, USGS): named by Schwabish as inspirations for the ten guidelines; not read.
- Correll & Gleicher (2014) and Hullman et al. (2015): cited by Schwabish for within-the-bar bias and alternatives to error bars; not read.
- Schwabish's book *Better Data Visualizations* (2020a) has a longer version of these guidelines; not read.
- The Bonferroni constants and the gap-weighting formula in Wainer 1997 were not re-derived.
- Figures and table cells in all three PDFs: I did not look at page images, so layout claims beyond the prose are not verified.
