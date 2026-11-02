# Reading notes: Few 2004 and Tufte 1983/2006 on tables

Written 2026-10-26. Sources are in Zotero: Few, *Show Me the Numbers* (2nd ed. 2012 pagination is not used here; the PDF is the 2004 first edition, Zotero SL8QSRFU, PDF UU24UYTW) and Tufte, *The Visual Display of Quantitative Information* (WHQ8JDRK) and *Beautiful Evidence* (VV36B9J8).

## What was read

  | Source                                                                                                                                      | Read                      | Notes on extraction                                                                                                                                                                                                                                                                                             |
  | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
  | Few 2004, ch. 3 (roles of tables and graphs, printed pp. 39-52), ch. 4 start (pp. 53-56), ch. 7 not read, ch. 8 (table design, pp. 155-184) | Yes                       | Clean text layer. Printed page = PDF page minus 20. Chapter 8's worked examples are figures; I read the prose, not the figures. Practice chapter 9 and ch. 7 (general design) not read.                                                                                                                         |
  | Tufte 1983/2001, p. 56 (table vs graphic on small data), pp. 178-180 (choice of design), plus data-ink chapters by search                   | Passages only             | Both Tufte PDFs are image-only scans. I OCRed them with ocrmypdf (tesseract) into the scratchpad; the OCR is noisy in figures and captions but the running text is legible. Page numbers below are printed pages, checked against the running headers I could read (for example "178 THEORY OF DATA GRAPHICS"). |
  | Tufte 2006, *Beautiful Evidence*, sparklines chapter (printed pp. 47-53)                                                                    | Opening pages (PDF 43-46) | The rest of the chapter and the book not read.                                                                                                                                                                                                                                                                  |

Not read: Few's other items in Zotero (dashboard design books, bullet graph spec, the Perceptual Edge web pages on grid lines, sparkline scaling and chartjunk), Tufte's *Envisioning Information* and *Visual Explanations*, and the rest of both Tufte books.

## Few 2004

### Table or graph (ch. 3)

- Tables encode values as text, which is why they support look-up and precision; graphs encode visually and need translation (p. 45).
- Few's complete list of reasons to use a table (p. 46): (1) the display will be used to look up individual values; (2) to compare individual values but not entire series; (3) precise values are required; (4) more than one unit of measure is involved; (5) both summary and detail values are included.
- Graphs show shape: trends, exceptions, comparisons of whole series, large data sets (pp. 48-50).
- He quotes Tufte that tables usually outperform graphics for sets of 20 numbers or less, then disagrees: "Although it is true that one's chance of seeing a meaningful pattern in [a] small table of numbers is greater than in one that is large, those patterns are much easier to see in a graph." His eight-number example (job satisfaction by income, education and age) hides a diverging pattern in the table that a graph designed for that pattern shows. A graph does not make patterns visible by itself; "we must design the graph to feature evidence of the particular story" (pp. 50-52). This is an illustration, not a test.
- Single numbers or two: write a sentence, not a table or graph (p. 39).
- Ch. 4 (pp. 53-56, partly read): five relationships a table can show; the simplest, one set of quantities against one set of categories, "function[s] as simple lists used for look-up."

### Table design (ch. 8, printed pp. 155-184)

- **Components.** Information (categorical labels, quantitative values, complementary text such as titles and headers) and support (white space and page breaks, rules and grids, fill colour). Terms: body, footers and group footers, row and column headers, spanner header and rule.
- **Delineating rows and columns, in order of preference.** (1) White space "is the preferred means... the least visible"; (2) fill colour; (3) rules; grids last. If rows are wide, either narrow the gaps between columns or widen the row spacing. The practical limit is white space equal to the height of the data; his example at 20 percent is hard to track across, 100 percent is fine, 150 percent wastes space. Space between columns greater than between rows leads the eye down; the reverse leads it across (pp. 158-160). This is the same claim as Schwabish rule 6 and Wainer's spacing, with a number attached, from his own examples.
- **Rules and grids.** "The problem with rules and grids is that they excessively fragment the data and introduce clutter." The best version of his examples has no grid, with rules only between the header, the body and the footer. A boundary around the table is "a waste of ink" unless other objects sit close. Use rules to group or highlight (a total column, one highlighted column), thin and light grey (pp. 160-163).
- **Fill colour.** Preferable to grids where white space alone fails, but only along one direction (rows or columns). Zebra striping in a very light grey helps tracking across long rows; too dark has three problems: contrast, looks like highlighting, and disrupts scanning down a column. Light fill for headers and footers that should not look more important; stronger fill only to highlight (pp. 163-164).
- **Columns or rows.** Ask how many items a category has, how long they are, and whether they form a time series or a ranking. Bidirectional (one category across, one down) puts more values close together than stacking both down the rows and "should almost always" be used when it fits. Time goes across the columns when space permits; rankings go down (pp. 164-166).
- **Groups and breaks.** Break by category, with just enough vertical space; repeat column headers in each group; keep the same structure in every group; group headers on one row in hierarchy order; start a group on a new page only to examine it in isolation (pp. 166-168).
- **Column sequence.** Categorical columns left of quantitative ones; hierarchical categories outer to inner left to right; a derived column (for example percent of total) immediately right of its source; columns to be compared adjacent; to compare items of one category within another, put the compared category's column to the right of the other (pp. 168-170).
- **Data sequence.** Numbers and dates are sorted by their natural order. Alphabetical is "useful for look-up purposes but isn't meaningful otherwise" and is fine for items with no natural order, such as customer names; "if items have a natural order that is meaningful, sort them in that order" (p. 170). This qualifies Wainer's "alphabetical is almost never the best way": Few allows alphabetical where the reader's task is to find a named item.
- **Alignment.** Quantitative values right-aligned, with the same number of decimals so the decimal point and last digit both line up; text left-aligned; dates any alignment but consistent digits (01/02/11, not 1/2/11); headers align with their column, except spanner headers centred. Centred text is acceptable only when every entry has the same character count (pp. 171-173). Identifier numbers (customer numbers, years as labels) are text, not quantities.
- **Number and date format.** Thousands separators; truncate to thousands or millions and say so in the title or header; negatives with parentheses or minus, and if parentheses, keep right alignment with positives. Months as two digits or three letters; flag day-month order for international readers; show no more date precision than needed (pp. 173-175).
- **Precision.** "The level of precision should not exceed the level needed to serve your communication objectives and the needs of your readers" (p. 175). Reconciliation needs pennies; an executive multi-year comparison may need millions. How many digits depends on the message: his worked example needs one decimal on percentages to separate two regions' ranks. State rounding in the title or header (pp. 175-176). Unlike Ehrenberg and Wainer he gives no digit count.
- **Fonts and emphasis.** One legible font throughout; digits of equal width; sans serif has a slight edge on screen; he says whether serifs aid legibility "isn't entirely clear, even after a comprehensive review of the research" (pp. 176-178). Use bold or colour to group and highlight; italics sparingly because they read slower (p. 178).
- **Summaries.** Ask whether column, row and group summaries would be useful "even if they weren't specifically requested" (sum, mean or median, count, min and max). Make summary columns visibly different from detail columns, subtly, so they are not read as another month. Summaries may go above the detail when they matter more, and may be repeated above and below (pp. 178-181).
- **Pages.** Repeat column headers and the current row header on each page of a multi-page table (pp. 181-183). This is the print version of Microsoft's and GOV.UK's "repeat the header row."

## Tufte, *Visual Display of Quantitative Information*

- Tables "usually outperform graphics in reporting on small data sets of 20 numbers or less. The special power of graphics comes in the display of large datasets" (p. 56). Tufte presents this as an answer to perceptual distortions of graphics, with no study.
- "Tables are clearly the best way to show exact numerical values, although the entries can also be arranged in semi-graphical form. Tables are preferable to graphics for many small data sets. A table is nearly always better than a dumb pie chart" (p. 178). He cites Ehrenberg 1977 for table design in a footnote on that page.
- A sentence is "a poor way to show more than two numbers because it prevents comparisons"; use a text-table, ordered by content or data values: "There are nearly always better sequences than alphabetical" (p. 178).
- Tables work well "when the data presentation requires many localized comparisons." His 410-number New York Times voting table: comparisons between elections read across a row, within-election analysis down the clusters; horizontal rules divide topical paragraphs; rows ordered to tell a story. A "supertable" attracts readers through "organized, sequential detail and reference-like quality. One supertable is far better than a hundred little bar charts" (pp. 179-180). That is a counterweight to Wainer's "split compound tables" and Few's chapter on one table per message; none of them tests it.
- Word-heavy sets of numbers can be a "wordy data graphic" close to straight text (p. 180).
- When a graphic serves as a look-up table, a muted grey grid helps (printed page not confirmed from the OCR). This is a graph rule, noted only because it parallels Few's use of light rules for grouping.

## Tufte, *Beautiful Evidence* (sparklines, printed pp. 47-53, opening pages)

- Sparklines are "small, high-resolution graphics usually embedded in a full context of words, numbers, images", "data-intense, design-simple, word-sized graphics." They should "often be embedded in text and tables, which provide a helpful context."
- A financial table of 24 numbers accurate to five digits beside sparklines showing "about 14,000 numbers readable from 1 to 2 significant digits. The idea is to be approximately right rather than exactly wrong" (p. 50, citing Tukey 1965).
- Colour-link the sparkline to the numbers (red for the oldest and newest, blue for the low and high), and show the recent value as a number at right.
- "Tables sometimes reinforce recency bias by showing only current levels or recent changes; sparklines improve the attention span of tables." A claim, with no study cited in the part I read.

## What this changes in `best-practices.md`

1. **Grades.** Few (previously S, by title) and Tufte (previously not read) become P for the points below.
2. **Table or chart.** Add Few's five-part list and the single-number rule; record that Few and Tufte disagree on small tables (Tufte: 20 numbers or fewer favour tables; Few: even eight numbers can hide a pattern a graph would show). Neither tests it. Cook & Teo's experiment is the only controlled evidence the notes have, and its sample is small.
3. **Rule 1 (alignment).** Few adds: same number of decimals so the last digit also aligns; identifier numbers are text; centre only when entries are equal length; header aligns with column; parentheses negatives must stay right-aligned.
4. **Rule 9 and 10 (rules and white space).** Few ranks the tools: white space, then fill, then rules, grids last. He gives a concrete white-space limit and zebra-stripe guidance. Koschat's 3 to 5 row bands, Few's zebra striping, GOV.UK's lines and Schwabish's subtle dividers are all variations on "minimal"; none is tested.
5. **Rule 8 (order).** Add the qualification that alphabetical order is right when the reader's job is to find a named item.
6. **Rule 3 (rounding).** Add Few as the fourth standard: purpose-dependent, with no digit count.
7. **New rules.** Bidirectional layout when it fits; derived column to the right of its source; same structure in every group and repeat headers per group and per page; summary columns visibly but subtly distinct; summaries may lead; one font, equal-width digits.
8. **Sparklines and in-cell graphics.** Tufte's claims are assertions; Schwabish and Few endorse them. See `regression-sparklines-missing.md` section 2.2 for the evidence on effectiveness (which this note does not change).

## Not verified

- Few ch. 7 and the practice chapter; Few's web articles on grid lines, sparkline scaling and chartjunk.
- Tufte's data-ink and chartjunk chapters were located by search but not read for this note; no data-ink claim is made here.
- The OCR of Tufte's running text could contain errors; every quotation above was checked against the OCR text, not the page image.
