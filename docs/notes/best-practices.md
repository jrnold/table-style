# Best practices for displaying data in tables

Research round 1, 2026-10-26. Evidence grades: **P** primary source read this session, **S** secondary summary only, **U** unverified (named from memory or a search hit, not read).

## Bottom line

Use a table when readers need exact values or look-up, or when the data have a few numbers of very different kinds. Use a chart for patterns. Once a table is justified, five things carry most of the benefit: right-align numbers with fixed precision per column, round hard, put the comparisons in columns, order rows by size or a meaningful order (not alphabetical by default), and strip the chrome (light header rule, no vertical lines, white space for groups). The evidence for all of these is long-standing practitioner consensus plus one small experiment, not a body of controlled studies.

## What the existing branches already have

Little. No branch has table guidance of its own.

- `data-visualization/HANDOFF.md`: tables are open question 10 and build item 4 ("gt / great_tables from the same tokens"). Nothing is written.
- `data-visualization` research notes: Few's "tables for look-up, graphs for patterns" (secondary only; `wickham_few_healy.md` says *Show Me the Numbers* was not read) and the style-guide survey's note that WCAG alt text can be a data table.
- jrviz `chart-defaults.md`: "Precise look-up → a table"; tabular figures, thousands separators, true minus, "p-values only in captions or tables."
- `technical-writing/research/style-guides-and-evidence.md`: Larkin & Simon 1987 (diagrams and tables can beat prose by indexing information).
- `ai-viz`: a data-table control condition (Tonglet 2025); not about table design.
- Zotero: Few, *Show Me the Numbers* (SL8QSRFU) and Hoaglin, Mosteller & Tukey, *Exploring Data Tables, Trends, and Shapes* (UA3HZIFK) are in the library. Ehrenberg, Koschat, Wainer (1992, 1997), Schwabish, Cook & Teo and Gelman 2011 were added 2026-10-26 to the Zotero collection `Table design` (tag `table-design`); only Ehrenberg and Koschat have PDFs.

## Table or chart?

- **Few 2004 (P, ch. 3):** use a table when the display will be used to look up values, to compare individual values (not whole series), when precise values are needed, when more than one unit is involved, or when summary and detail appear together; one or two numbers go in a sentence. Graphs show shape: trends, exceptions, whole-series comparisons, large data. See `reading-few-tufte.md`.
- **Tufte 1983 (P, pp. 56, 178-180):** tables "usually outperform graphics in reporting on small data sets of 20 numbers or less"; tables are "clearly the best way to show exact numerical values" and are good where many localized comparisons are needed (his "supertable"). Few disagrees for small sets: an eight-number table can hide a pattern a purpose-built graph shows. Both are illustrations, not tests.
- **GOV.UK Analysis Function (P):** demonstration tables compare values, show percentages, indices or summary statistics, or show values of very different sizes together. Charts are for patterns, trends and relationships. Reference tables for large datasets belong in accessible spreadsheets.
- **Ehrenberg 1977, rule 6 (P):** graphs convey qualitative results (up, down, curved, small) that a sentence can often convey too; they say little about the quantities.
- **Gelman, Pasarica & Dodhia 2002 (S), Kastellec & Leoni 2007 (S):** the case for graphs over tables, especially for regression coefficients and post-estimation quantities. Gelman's 2011 JCGS "Why tables are really much better than graphs" is satire (April Fools), so don't cite it as a defense of tables.
- **Cook & Teo 2011, PLOS ONE (P, abstract plus results read):** randomized cross-over, 20 volunteers from one university, simulation-study results. Graphs were faster by about 27 s per question. Accuracy was equal for the 10 postgraduates (tables 80%, graphs 78%); undergraduates did worse with tables (60% vs 82%). Small sample, custom graphs, artificial questions. Their review of 313 articles found 38% of tables compared horizontally, 36% had more than 100 numbers, and 86% showed three or more digits.
- **Koschat 2005 (P):** two reasons for a table beyond look-up: the reader can turn numeric data into their own graphs or models, and a table shows the data with "minimal intervention" (pp. 32-33).
- **Knaflic 2015, 2019 (P, secondary to Few):** use the number itself for one or two numbers; tables are read (the "verbal system") and suit a mixed audience looking up their own row, or mixed units; graphs are faster for patterns (assertion, no study); a table in a live talk is "rarely a good idea." See `reading-knaflic.md`.
- **Schwabish 2020 (P):** tables are for exact values and are "not the best solution if you want to show a lot of data or... in a compact space" (p. 152). His tenth guideline is to *add* visualizations (bars, icons, heatmaps, sparklines) where appropriate, and he says he is not proposing that tables be replaced by charts (p. 171); only his regression example is turned into a chart (pp. 175-176).
- **Wainer 1992, 1997 (P):** elementary-level questions (extract a value) are best answered with a table, intermediate and overall questions (trends, groupings) may be easier with a graph, but well-prepared tables can serve higher levels (1997, p. 28). Neither tests this.

Rule of thumb that survives all of these: a table that someone must scan for a pattern is probably a chart. A table that someone looks things up in or copies from is correctly a table.

## Rules where the sources agree

Each rule lists where it comes from. "Agreement" below means independent sources, not that it has been tested.

### Layout and numbers

1. **Right-align numbers; left-align text; align headings with their column.** GOV.UK (P), Schwabish (P, rules 3 and 4). Decimal-align when the number of decimals varies. Schwabish adds lining (not oldstyle) figures of equal width, and in regression tables hanging asterisks and closing parentheses to the right of the digits so decimals line up (pp. 156, 166). Koschat (P) requires digit alignment within columns (p. 33); his Fig. 6 deliberately staggers numbers vertically within a row of a wide table to help the eye separate entries (p. 37). That is a qualified exception, not a call for left-aligned numbers.
2. **Same precision within a column.** GOV.UK (P). Few (P): the same number of decimals so the decimal point and last digit both align; if negatives use parentheses, keep them right-aligned with positives.
3. **Round aggressively.** Ehrenberg rule 1 (P): two significant ("effective", meaning varying) digits, because people do mental arithmetic only after rounding to one or two digits. Koschat 2005 (P): five digits or fewer (memory span, Miller 1956; he rescales units, e.g. millions, first), and retaining too many digits distracts from the leading ones. The two standards differ: Ehrenberg's is far stricter and aimed at readers who compare across entries; state which one a rule uses. Wainer 1992/1997 (P) rounds to two digits on a statistical argument: the standard error scales as 1 over the square root of n, so a second digit on a correlation of .25 needs n near 40,000; he rounds for communication and says to footnote that unrounded values are available (1997, p. 6, n. 3). Schwabish (P) warns against too few digits as well, since whole-number GDP growth "masks important variation" (p. 157). Few 2004 (P) gives no digit count: precision "should not exceed the level needed to serve your communication objectives and the needs of your readers" (pennies to reconcile accounts, millions for an executive comparison), and the title or header should say what was rounded. Cook & Teo's review found 86% of simulation tables showed three or more digits. GOV.UK (P): rounding depends on the audience, and analysts who recompute need more; rounded totals may not sum.
4. **Comparisons go down columns, not across rows.** Ehrenberg rule 3 (P), Koschat (P), GOV.UK "present data in columns" (P).
5. **Put the figures close together; use thousands separators; lead with a zero (0.3, not .3).** GOV.UK (P).
6. **Units once.** In the title if shared, otherwise in the column heading (GOV.UK, P). Schwabish (P, rule 7) allows units in the title or column head, or on the first row only.
7. **Row and column averages or totals give the eye a focus.** Ehrenberg rule 2 (P). GOV.UK (P): totals bottom or right by convention, top or left if readers need them first; bold sparingly; rule above and below.
8. **Order rows by size or a natural order.** Ehrenberg rule 4 (P): order by size "brings order out of chaos." Wainer 1992/1997 (P): by size, naturally (time), or by interest (put compared rows adjacent); "alphabetical order is almost never the best way to go." He concedes it makes look-up harder and adds a numbered locator index (1997, pp. 21-22). Schwabish (P) calls alphabetical-by-author "the least useful way" for a literature table (p. 171). Few (P) and Tufte (P, p. 178) agree on data order, with Few's qualification: alphabetical is right when the reader's task is to find a named item. GOV.UK (P): natural, harmonized or subject order; don't sort alphabetically where that is meaningless; caution that rank differences may be noise. Google and Microsoft: logical order, alphabetical only as a fallback (P).

### Chrome

9. **Minimal rules.** Butterick (P): turn all borders off, add back only where they help. GOV.UK (P): at minimum a line under the header and lines around summary rows. Schwabish (P, rule 2): subtle dividers, light shading or bold to set off total columns. Koschat (P, his judgment, untested): light horizontal rules or bands every 3 to 5 rows help tracking, or bands set by subject groupings (his Fig. 3 uses five). Few (P, ch. 8): rank the tools white space, then light fill, then rules, grids last; the best of his examples has rules only between header, body and footer, and a border around the table "a waste of ink" unless other objects crowd it.
10. **White space groups rows.** GOV.UK (P) (adjacent objects are read as related), Schwabish (P, rules 6 and 9: more space between rows than columns pulls the eye across, and the reverse pulls it down; group repeated labels with spanners). Wainer 1997 (P): space rows by gaps in the sorted values. Few (P) puts a number on row spacing from his own examples: 20 percent of the data height is hard to track across, 100 percent is the practical limit, 150 percent wastes space. Ehrenberg rule 5 (P): wide double or triple spacing spreads the columns apart and defeats comparison, so spacing should be tight within a group.
11. **Shading: light, and never the only carrier of meaning.** GOV.UK (P): WCAG 1.4.1, contrast at least 3:1; treats shading as something to avoid. Koschat (P): actively uses light shaded columns to group non-adjacent comparisons and calls it beneficial (pp. 34-35); light hues over gray. Few (P) allows very light zebra striping across long rows (Knaflic recommends against it in favour of white space and limited light borders), and warns that dark fills hurt contrast, look like highlighting and break scanning down a column. The sources differ in emphasis, not in a tested result.
12. **Emphasis sparingly.** Schwabish (P, rules 1 and 8): offset heads, highlight outliers. Wainer 1992/1997 (P): highlight entries whose residual from an additive model exceeds twice the root mean squared residual, with a sign so direction survives without colour. GOV.UK: no italics, bold sparingly (P, text documents).

### Titles, headings, notes

13. **Every table has a title; say the message.** GOV.UK (P): a headline title plus a subtitle giving data, geography and period. Google and Microsoft (P): introduce with a full sentence, or caption when more than one table is nearby.
14. **Precise column headings.** Microsoft (P): "Employee", not "Name". Sentence case, no ending punctuation (Google, Microsoft, P). Don't let header plus cell form a sentence (localization; Microsoft, P).
15. **Never leave a cell blank or use a dash for "no value".** Microsoft (P): write "Not applicable" or "None." GOV.UK points to its separate symbols guide (not read). For numeric tables, define each symbol in a note and distinguish zero, suppressed, and not available.
16. **Footnotes: avoid; if needed, markers go in titles, headings or row labels, never in data cells.** GOV.UK (P). Google (P): put them directly after the table.
17. **Source under the table.** GOV.UK (P).

### Technical-writing tables (prose documents, docs sites)

18. **Use a table for two-dimensional data with three or more attributes per item.** Lists for single-unit items, definition lists for pairs. No tables for layout, code, or a single row or column. Avoid tables inside numbered steps. Google (P), Microsoft (P).
19. **Parallel cell content.** Microsoft (P). Keep cells brief, ideally one line; limit columns; key (identifying) column on the left (P).
20. **Don't merge cells.** Google (P). GOV.UK (P): only in HTML with correct markup, never in spreadsheets or documents.
21. **Split a long or multi-level-header table.** Google (P).

### Accessibility and format

22. **Real table markup, never an image of a table.** GOV.UK (P): images of text fail WCAG 1.4.5. Use header cells with scope (Google, P). No blank rows or columns used as spacers (GOV.UK, P).
23. **Repeat or freeze the header row on long tables.** Microsoft (P), GOV.UK Word guidance (P).
24. **Indentation for hierarchy is fine in demonstration tables, bad in machine-readable ones.** GOV.UK (P).
25. **Responsive tables.** Google, Microsoft (P). Few columns, short cells.

### Structure and content (from the full reads of Wainer and Schwabish)

26. **Decide the table's purpose first; don't serve exploration, communication and archiving at once.** Wainer 1997 (P, p. 4): "rules governing these two purposes are often antithetical." Schwabish (P, p. 151): first ask whether a visual is needed at all.
27. **Don't mix unrelated variables or several dependent variables in one table; split them and place the tables on facing pages.** Wainer 1997 (P, pp. 18, 24), citing Hambleton & Slater 1995 (not read) that compound tables were the most misunderstood NAEP display.
28. **Don't print a standard error beside every number when readers mostly compare.** Wainer 1997 (P) gives a conservative column-level error term instead and moves the full set to a separate table; Koschat (P) adds an interval graphic; the usual convention prints parentheses. This is a regression-table question, see `regression-sparklines-missing.md`.
29. **A title that states the conclusion.** Schwabish (P, p. 153); GOV.UK headline title (rule 13).
30. **Put the comparison categories across the columns when they fit; time goes across, rankings go down.** Few (P, ch. 8): bidirectional layouts put more values close together than two stacked down the rows.
31. **A derived column sits immediately right of its source; columns to be compared sit adjacent.** Few (P, ch. 8).
32. **Groups keep the same structure; repeat column headers in each group and on each page, and repeat the current row header on a new page.** Few (P, ch. 8); Microsoft and GOV.UK (P) for the header row.
33. **Make summary rows and columns visibly but subtly different from the detail; they may lead the table when they matter more.** Few (P, ch. 8), Wainer (P), Ehrenberg rule 2 (P).
34. **One legible font, digits of equal width (lining, tabular).** Few (P), Schwabish (P).
35. **Descriptive (baseline) tables: per group, mean and SD or median and a centile range, counts and proportions for categories, missing counts; no standard errors or confidence intervals as descriptions of spread, and no significance tests of baseline differences.** CONSORT item 15 and STROBE item 14a (P, both E&E texts read); JAMA (P, earlier round). Reporting guidelines for trials and observational studies, not layout studies.
36. **Outcome tables: per-group summaries plus the effect for the contrast with its confidence interval, not separate intervals per group; P values may accompany but not replace intervals; for binary outcomes give absolute and relative effects; say which covariates were adjusted for.** CONSORT items 17a and 17b, STROBE item 16a (P).

## Where the sources disagree or are thin

- **Gridlines vs none.** Practitioners converge on "few and light," but there is no experimental test I found. Koschat's light bands of 3 to 5 rows are the one specific recommendation, and it is his judgment.
- **Tables vs graphs for statistical results.** The pro-graph papers (Gelman 2002, Kastellec & Leoni 2007, Cook & Teo 2011) are mostly advocacy plus a small experiment. Koschat 2005 (P) answers Gelman et al. directly and defends tables as a complement; for model summaries his Fig. 6 is a hybrid (keep the numbers, add a graphical interval column), so his answer to "table or coefficient plot" is both. Another study cited in a search summary found tables more accurate than graphs; I did not read it (U).
- **Regression tables.** See `regression-sparklines-missing.md` section 1 for the evidence and its disagreements; Schwabish's layout (estimate with standard error in parentheses below, right-aligned with asterisks and parentheses hung to the right) is the house default. Rules 35 and 36 come from the CONSORT and STROBE explanation texts. Jann 2014 (P) is a software paper with an argument for plots over regression tables and gives no table rules.
- **Symbols for missing and suppressed values.** GOV.UK has a separate guide; not read.
- **Sparklines and in-cell charts:** see `regression-sparklines-missing.md`. Schwabish (P) endorses small bars, icons, heatmaps and sparklines in tables (rule 10) without testing them. Tufte 2006 (P, pp. 47-53, opening pages) asserts that a sparkline beside a financial table's 24 numbers adds about 14,000 readable numbers ("approximately right rather than exactly wrong") and that sparklines reduce recency bias; no study is cited in the pages I read.
- **Centred numbers.** Knaflic sometimes centres table numbers and text for column separation; Few, Schwabish and GOV.UK right-align numbers. Untested.
- **Time across or down.** Few puts time across the columns; Ehrenberg's "comparisons down columns" puts a time series down the rows. Untested.
- **Small tables: table or graph.** Tufte says tables for 20 numbers or fewer; Few says an eight-number table can hide a pattern. Neither tests it.
- **One big table or several.** Wainer 1997 and Few split by message; Tufte's "supertable" (410 numbers, pp. 179-180) says one organized table can beat a hundred little charts. Untested.
- **Sort by data or alphabetical.** Wainer and Schwabish (P) sort by data and Wainer adds a locator index; GOV.UK allows alphabetical only where meaningful. Look-up and pattern-finding pull in opposite directions; untested.
- **Standard errors in the table.** See rule 28; four sources, four answers, no test.

## Not yet verified

- Schwabish 2020 and Wainer 1992/1997 are now read in full (Zotero PDFs); see `reading-wainer-schwabish-full-text.md`. None of the three tests anything; Wainer 1997 says his rounded table "awaits empirical verification." Not read: Wainer 1993 (*Chance*), Walker & Durost 1936, Clark 1987, Hambleton & Slater 1995, Cherdarchuk 2014, Hansen 1991, Schwabish's book, Correll & Gleicher 2014, Hullman et al. 2015.
- Knaflic 2015 and 2019: table passages and exercises 2.1-2.2 read; see `reading-knaflic.md`. Few 2004 ch. 3 and ch. 8 and Tufte 1983 pp. 56 and 178-180 and 2006 pp. 47-53 read; see `reading-few-tufte.md`. Not read: Wilke, Few's other books and web articles, the rest of the Tufte books (the data-ink chapters were not read for tables).
- Datawrapper's table guidance: only found help-page titles.
- Koschat 2005 is now read in full; see `reading-schwabish-wainer-koschat.md`. Koschat's reference list gives Gelman 2002 as pp. 121-131; Crossref (10.1198/000313002317572790) says 121-130, which this note uses.
- booktabs documentation (the "no vertical rules" rationale by Fear): not read; the CTAN page has no content.

## Suggested next steps

1. ~~Read Wainer 1997, Wainer 1992 and Schwabish 2020~~ Done 2026-10-26; see `reading-wainer-schwabish-full-text.md`.
   1b. Regression tables, sparklines, and missing/suppressed values are covered in `regression-sparklines-missing.md`; its "where sources disagree" section is the input for the rules.
2. A second pass on statistical-table specifics: regression tables, tables with intervals, missing/suppressed symbols, and number formatting (locale, minus sign, significant figures).
3. Turn this into rules in the same shape as jrviz (ID, grade, tier) and decide whether tables extend jrviz or the tech-writing plugin. The technical-writing house style (no em dashes, sentence case) already covers cell text; the numeric rules belong with jrviz tokens (the HANDOFF's item 4: gt / great_tables).

## Sources

- Google developer documentation style guide, Tables. <https://developers.google.com/style/tables> (P)
- Microsoft Writing Style Guide, Tables. <https://learn.microsoft.com/en-us/style-guide/scannable-content/tables> (P)
- UK Government Analysis Function, Data visualisation: tables. <https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables> (P)
- Butterick, Practical Typography, Tables. <https://practicaltypography.com/tables.html> (P, partial)
- Ehrenberg, A. S. C. (1977). Rudiments of numeracy. *JRSS A* 140(3): 277-297. (P, via worrydream.com PDF)
- Koschat, M. A. (2005). A case for simple tables. *The American Statistician* 59(1): 31-40, doi:10.1198/000313005X21429. (P, partial)
- Cook & Teo (2011), *PLOS ONE* : "The Communicability of Graphical Alternatives to Tabular Displays of Statistical Simulation Studies," 6(11): e27974. <https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0027974> (P)
- Knaflic, C. N. (2015). *Storytelling with Data.* Wiley. (P, table passages; Zotero EBRNA8DD) and (2019) *Storytelling with Data: Let's Practice!* Wiley. (P, exercises 2.1-2.2; Zotero 5EUVRYPM)
- Few, S. (2004). *Show Me the Numbers: Designing Tables and Graphs to Enlighten.* Analytics Press. (P, ch. 3 and 8; Zotero SL8QSRFU)
- Tufte, E. R. (1983/2001). *The Visual Display of Quantitative Information.* Graphics Press. (P, pp. 56 and 178-180, from OCR of the scanned PDF; Zotero WHQ8JDRK)
- Tufte, E. R. (2006). *Beautiful Evidence.* Graphics Press. (P, sparklines chapter opening pages, from OCR; Zotero VV36B9J8)
- Schwabish, J. (2020). Ten guidelines for better tables. *J. Benefit-Cost Analysis* 11(2): 151-178, doi:10.1017/bca.2020.11. (P, Zotero 699VV5XS)
- Wainer, H. (1992). Understanding graphs and tables. *Educational Researcher* 21(1): 14-23. (P, Zotero JJSGMCQF)
- Wainer, H. (1997). Improving tabular displays, with NAEP tables as examples and inspirations. *J. Educational and Behavioral Statistics* 22(1): 1-30. (P, Zotero 5XM8759A)
- Gelman, A., Pasarica, C. & Dodhia, R. (2002). Let's practice what we preach. *Am. Statistician* 56(2): 121-130. (S)
- Kastellec, J. & Leoni, E. (2007). Using graphs instead of tables in political science. *Perspectives on Politics* 5(4): 755-771. (S)
