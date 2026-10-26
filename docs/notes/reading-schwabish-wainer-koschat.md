# Reading notes: Koschat 2005 (read in full); Schwabish 2020 and Wainer 1992/1997 were not available then (see reading-wainer-schwabish-full-text.md)

Written 2026-10-26. Page numbers are journal pages (Koschat 2005, *The American Statistician* 59(1), pp. 31-40).

## Status of the three requested readings

| Paper | Read? | Why |
|---|---|---|
| Koschat 2005 | Yes, all 10 PDF pages (journal pp. 31-40) | PDF supplied by the parent session |
| Schwabish 2020, *J. Benefit-Cost Analysis* 11(2): 151-178 | **No** | Cambridge Core is paywalled (Crossref license, OpenAlex and Unpaywall all say closed; the Chrome session has no institutional access: "Get access" page only). The only free-looking copy is a third-party course page (dl1.cuni.cz) that requires a login; I did not use it. |
| Wainer 1997, *JEBS* 22(1): 1-30 | **No** | SAGE paywalled; OpenAlex/Unpaywall report no open copy. The ETS pages for the related technical reports render with no PDF link in static HTML. |
| Wainer 1992, *Educational Researcher* 21(1): 14-23 | **No** | Paywalled. The SAGE "studysites" PDF that a search surfaced returns 404. The ETS Research Report version (Wiley, doi 10.1002/j.2333-8504.1992.tb01441.x and tb01443.x) returns 403 to scripted download. |

Nothing below on Schwabish or Wainer is from memory; those sections are empty on purpose. Ways to get them: an institutional login, an interlibrary loan, or the user fetching the PDFs by hand (the ETS Research Report copies of Wainer 1992 may be free in a normal browser session). The ten Schwabish headings in `best-practices.md` remain secondary (R-bloggers summary).

Abstracts that were read (Cambridge Core page and Crossref/SAGE abstract via search results), for orientation only:

- Schwabish 2020 abstract: tables are for "the exact values of your data or estimates"; they are "not the best solution if you want to show a lot of data or if you want to show the data in a compact space"; a good table helps readers "find specific numbers and discover patterns and outliers"; the paper gives 10 guidelines and redesigns six tables from earlier JBCA articles. Its reference list includes Few 2004, Cherdarchuk (Dark Horse Analytics, "Clear off the Table", 2014), Correll and Gleicher 2014 (error bars), Hullman et al. 2015, and the USGS *Suggestions to Authors* (1991). So the paper cites some graphical-uncertainty work, but I have not seen how it uses it.
- Wainer 1997 abstract (via search result, not the article): "four guidelines" for tables, illustrated with NAEP tables, plus a theoretical structure for items that test table-reading. Not read; do not cite the guidelines.
- Wainer 1992 abstract (via search result): three historic cases of displays in discoveries, three levels of information for a theory of display, three steps to improve tabular presentation. Not read.

## Koschat 2005, "A case for simple tables"

Type of paper: an essay with worked examples from magazine-publishing data. **There is no experiment and no empirical test of any guideline.** The only quantitative statements are a count of display types in three business-magazine issues (Fig. 4, p. 35) and a review of 11 introductory business-statistics texts that spent 1.2% to 8.9% of their pages on data display (p. 38). Rationale for each point is argument, one appeal to Miller (1956), and "in my experience".

### Argument for tables (Section 2, pp. 31-33)

Three reasons for numbers in a display (p. 32-33):
1. A numerical display shows data "in their original form" with minimal intervention, whereas graphical or model transformations can introduce bias that is invisible to the end user.
2. Numbers can be re-used: "It is easy to translate numbers into graphs or parameters of a model. It is much harder, if not impossible, to take the reverse route."
3. Numbers often need less explanation than glyphs or modeled constructs, especially in business, where readers "want to see" their sales numbers.

He also argues the row/column structure is universally understood (all numbers in a row belong to a "case", all in a column to a "variable"; p. 31-32). He does not claim tables beat graphs: "I do not wish to suggest that the presentation of numerical information is uniformly better" (p. 33), and again at p. 38: "I do not claim that a table is always the preferred display."

### Guidelines (Section 3, pp. 33-35)

The paper is explicit that these are not a style guide and not rules: "not intended as a comprehensive style guide" and they do not "absolve the analyst from reconciling often-conflicting considerations" (p. 35). Four principle areas:

| # | Guideline | Page | Rationale given |
|---|---|---|---|
| K1 | Put the comparisons within columns, not rows | 33 | Fig. 2 shows the same three numbers as a row and a column. Ranking two numbers is decided by the left-most digit where they differ, so the comparison "is reduced to the inspection of a single digit"; that is easy when digits are vertically aligned. Argument only, no test. |
| K2 | Place rows (and columns) to be compared close together; sort rows on the principal column when sensible | 33 | Data suggest groupings. In the redesign he kept rows in order of 2001 total revenue and regrouped columns by revenue stream. |
| K3 | Put the entries of greatest interest in the upper-left quadrant | 33 | "we tend to read from left to right and top to bottom". Assumed, not tested. |
| K4 | Limit each entry to about five digits (rescale units, then round) | 33 | Miller (1956): about seven digits retained after one pass, so "five digits or fewer". Also "the left-most digits of a number are more important"; too many digits "hinders the reader from paying attention to the more important digits." |
| K5 | Add thousands commas and align corresponding digits within each column | 33 | Makes the reader's mental rounding easier. Example: revenue in $ millions, rounded to the nearest million. |
| K6 | Few lines. A full grid is "useless"; use horizontal lines to make bands of 3 to 5 rows | 34 | Bands "sufficiently wide and distinct to be easily traceable" across the row but narrow enough that a row's position is easy to find. "If the sole purpose of lining is to help the reader orient herself, the number of rows within each band should be between three and five" (Fig. 3 uses five). Bands may instead follow subject groupings, in which case band size varies. |
| K7 | Shade selected columns or rows lightly | 34-35 | Creates column bands and groups rows or columns that are not adjacent but should be compared. Caution: shading is "a delicate addition"; readability of text drops as the tint darkens; "lightly hued background colors are preferable to gray"; if only gray is available, dark enough to structure and light enough to read. |
| K8 | Alternatives to lining/shading: extra line spacing every five rows, or a distinct font for the shaded cells | 35 | Offered for "minimal use of ink" adherents; Fig. 6 demonstrates them. |
| K9 | The "Socratic Principle": "The unexamined table is not worth showing!" | 35 | Reject default spreadsheet and statistics-package tables (Fig. 1 is an Excel table shown to senior management at a publisher). |

Fig. 1 (original) fails because "its entries must be easy to compare" and "entries and comparisons that are of special interest should be prominently displayed" (p. 33); it is a grid with many lines and no ordering of columns by theme.

### Graphically enhanced tables (Section 4, pp. 35-37)

- **Circles proportional in area to the entry, within each row only** (Fig. 4): induces a within-row share comparison. Angled column labels let long labels fit (p. 35). Note the caution "within each row, but not across rows" (a scale caveat).
- **Bars next to a frequency table** (Fig. 5): the table is the explicit tabulation step of a histogram; his experience is that readers, even with an intro statistics course, "have difficulties interpreting" a histogram but not the table with bars (p. 36). Anecdotal.
- **Estimates and standard errors: add a graphical confidence-interval display next to the table** (Fig. 6, pp. 36-37). Two numeric columns of interval endpoints are "an imperfect display" because comparing intervals means comparing the upper end of one with the lower end of another across different columns. The table keeps the numbers so the reader can recompute at another confidence level. Fig. 6 also uses a different font size and line spacing for structure and "broke the horizontal alignment": numbers are offset vertically within a row "to improve item identification". Simultaneous Bonferroni intervals with joint coverage above 99% are used (p. 37).

### Dynamic tables (Section 5, pp. 37-39)

For high-volume data, many simple tables beat one complex multiway layout ("lacks the self-explanatory immediacy of a simple table", p. 36-37). OLAP cubes (Fig. 7) let the analyst slice and drill down to low-dimensional subcubes, "Preferred low-dimensional subcubes are tables" (p. 37). Fig. 8b-c: bookstore unit sales by editorial category and quarter, then rows ranked by annual volume and values replaced by row percentages; a table with column shares shows that all categories fell together in Q2. Interface principles: visual representation of every dimension and variable, feedback about current view, no clutter, easy backtracking, direct manipulation (p. 38-39). Largely outside our scope except the idea that sorting rows and switching between counts and shares is the analyst's main table-making move.

### Discussion claims (Section 6, pp. 38-39)

- Statistical education neglects tables: of 11 intro business-statistics texts reviewed, 1.2% to 8.9% of pages cover data display; only two discuss design principles; none gave guidance on building informative tables (pp. 38-39).
- In the business-magazine count (Fig. 4), tables are fewer than graphs but take more space; most graphs are time-series plots and time-series bar charts (p. 38).
- He cites Gelman, Pasarica & Dodhia (2002) as pointing out that research journals show findings mainly in "often-perfunctory tables" (p. 38), and credits earlier table work to Walker and Durost (1936), Ehrenberg (1981, 1986), Wainer (1992, 1993, 1997a, 1998) and Tufte (2003) (p. 31).

## Points that correct or qualify docs/notes/best-practices.md

1. **Wainer's four guidelines are not in Koschat.** `best-practices.md` ("Not yet verified") says "Wainer's four guidelines are cited by Koschat". Koschat cites Wainer only as a reference in the introduction and discussion (pp. 31, 38) and never lists or paraphrases them. Remove that sentence; the guidelines themselves remain unread.
2. **"Light horizontal rules or bands every five rows" (rule 9 in best-practices.md) should say 3 to 5 rows, and be marked as Koschat's judgment.** Koschat's Fig. 3 uses five-row bands, and he states a range of three to five (p. 34), with the alternative of band sizes set by subject groupings. There is no test of any of it.
3. **Koschat does not endorse strict right-alignment in all cases.** Rule 1 (right-align numbers; align decimals) conflicts mildly with Koschat Fig. 6, where he deliberately breaks horizontal alignment with a vertical offset of the numbers inside each row to help the reader see where one number ends and the next begins (p. 37). That is a within-row stagger for a wide table, not a call for left-aligned numbers, and his text in Section 3.3 does require digit alignment within columns (p. 33). Record it as a qualified exception rather than a disagreement.
4. **Digit count: Koschat's target is "five digits or fewer", not two significant digits.** Rule 3 pairs Ehrenberg's two effective digits with Koschat's "too many digits distract". The two are not the same standard. Koschat's reason is memory span (Miller 1956, about seven digits) and he rescales units (millions) first; Ehrenberg's is that mental arithmetic works on one or two digits. For a reader who must compare across entries, Ehrenberg's is far stricter. Note both in the rule.
5. **Shading advice conflicts with the "avoid shading" lean in rule 11.** Rule 11 says "Shading: avoid, or keep it light" (GOV.UK, Koschat). Koschat actively uses shaded columns to group non-adjacent comparisons and calls it beneficial (pp. 34-35), with the same caveat on tint. So the sources do not agree that shading is a last resort: GOV.UK warns about meaning carried by shade alone, Koschat recommends light shading for grouping. The disagreement is one of emphasis; there is no test.
6. **Koschat is not a pro-graph source and is a counter-weight to Gelman et al.** `best-practices.md` groups the table-versus-graph literature as mostly pro-graph advocacy. Koschat (2005) responds directly to the Gelman, Pasarica & Dodhia (2002) argument, defending tables as a complement to graphs (p. 33, p. 38). His own strongest recommendation for model summaries (Fig. 6) is a hybrid: keep the numbers, add a graphical interval column. That resolves the "regression table versus coefficient plot" question for him as "both", which is a position the next research round on regression tables should record.
7. **Koschat's reasons for tables are about reuse and transparency, not look-up.** The "Table or chart?" section frames tables as look-up and charts as patterns. Koschat adds two other reasons: data in numeric form can be turned into graphs or models by the reader, and a table shows data with "minimal intervention" (pp. 32-33). Add these to the list of reasons to choose a table.
8. **Citation metadata.** Koschat's reference list gives Gelman et al. as pp. 121-131; the user's task text and Crossref-style citations give 121-130. I did not verify which is right (the Zotero item T6LQDJEV came from a prior import with doi 10.1198/000313002317572790).

## Zotero state (for traceability)

Collection "Table design" (key N46ZAREK), tag `table-design`. Items: Ehrenberg 1977 XU5FBEVV (PDF attached), Koschat 2005 Q87UE39E (PDF attached), Wainer 1992 JJSGMCQF, Wainer 1997 5XM8759A, Schwabish 2020 699VV5XS, Cook & Teo 2011 5JAVSK52 (exact title "The Communicability of Graphical Alternatives to Tabular Displays of Statistical Simulation Studies", PLoS ONE 6(11): e27974), Gelman 2011 V9HZADAQ, plus the two existing items Gelman, Pasarica & Dodhia 2002 T6LQDJEV and Kastellec & Leoni 2007 HTM7UW8D, which were filed into the collection and tagged.
