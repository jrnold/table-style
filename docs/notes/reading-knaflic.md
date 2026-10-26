# Reading notes: Knaflic on tables

Written 2026-10-26. Sources in Zotero: *Storytelling with Data: A Data Visualization Guide for Business Professionals* (2015; EBRNA8DD, PDF 49RTETIX) and *Storytelling with Data: Let's Practice!* (2019; 5EUVRYPM, PDF ZTTUZ78X). Both have a clean text layer. Printed page numbers are not used because the PDF text layer drops many page headers; sections are cited by name.

## What was read

- *SWD* 2015, ch. 2 "Choosing an effective visual": the sections on simple text, tables and heatmap (printed pp. 38-43), plus the table passages in ch. 3 (Gestalt: proximity and similarity in tables; alignment, upper-left justification), ch. 4 (the rainbow-coloured rank table) and ch. 5 (super-categories).
- *Let's Practice!* 2019, exercises 2.1 (improve this table) and 2.2 (meals served over time), with her solutions.
- Not read: the rest of both books (they are mostly about graphs and narrative); the instructor's material.

## What she says

- **Table or number.** One or two numbers: use the numbers themselves, not a table or graph, which makes them "lose some of their oomph" (SWD ch. 2). Same as Few and Tufte.
- **What a table is for.** Tables "interact with our verbal system, which means that we read them." They are "great for... communicating to a mixed audience whose members will each look for their particular row of interest," and easier than graphs when several units of measure are involved. Graphs "interact with our visual system, which is faster," so a well-designed graph "will typically get the information across more quickly than a well-designed table." This is an assertion; she cites no study.
- **Tables in live presentations** are "rarely a good idea" because the audience reads instead of listening. Ask what the point is and pull out the piece of interest, or put the full table in an appendix (SWD ch. 2). This is a presentation rule, not a document rule.
- **Borders.** The design should "fade into the background"; use light grey borders, minimal borders, or white space (Fig. 2.4, heavy vs light vs minimal). Pushes borders to the background or removes them (SWD ch. 2). Agrees with Few, Schwabish, Koschat and GOV.UK.
- **Zebra striping.** "I recommend against shading every other row and instead am an advocate for white space (and limited light borders)" (Practice, solution 2.1). Few allows very light zebra striping on long wide rows. Disagreement of emphasis; neither tests it.
- **Alignment.** Numbers right-aligned or decimal-aligned "allows you to easily eyeball relative size" (Practice). She "sometimes opt[s] for center alignment" of table text and numbers for the separation it makes between columns, and calls it a trade-off, unlike Few (who allows centring only for equal-length entries) and Schwabish (right-align). Treat centring numbers as her preference, not a rule. In graphs she avoids centred text.
- **Upper-left reading order ("the zigzagging z").** Put the most important data at the top and left, and left-justify the title and column titles at the upper left so readers see how to read the table before the data (SWD ch. 3; Practice 2.1). In her exercise she re-sorts tiers into their natural order (A+ above A) and groups the accounts columns and the revenue columns under shared titles with narrower columns.
- **Rounding.** Two decimals on a percent column is "a lot" given the scale of the numbers; it "can make the numbers themselves harder to interpret and recall and may convey a false sense of accuracy." No single right answer; she rounds percentages to whole numbers and keeps one decimal on revenue in millions (Practice 2.1). Same direction as Ehrenberg, Wainer and Few, no digit rule.
- **Totals and checks.** She wants a Total row and checks that the percentage columns sum to what they claim (they summed to 81.16 percent and 95 percent, so she could not tell what they were percentages of). Reader-side evidence for stating the base and including totals (Practice 2.1). An anecdote, not a test.
- **Focus attention inside a table.** The first row of column titles draws the eye; direct attention to the data with sparing colour or by outlining a cell, column or row; or heatmap (colour intensity) or embed bars. Embedded bars show the shape of a distribution but make same-row comparison between two bar columns harder because they lack a common baseline (Practice 2.1, Fig. 2.1d). A heatmap legend is required (SWD ch. 2).
- **Heatmaps.** "Our eyes are pretty good at picking out big differences in intensity, but we have a harder time with more minor differences" (Practice 2.2). Use varying saturation of one colour, not a rainbow: she describes a table of drug sales ranks coloured red to purple where "everything was different, which meant that nothing stood out" (SWD ch. 4).
- **Super-categories.** Group many rows under labelled super-categories (age, race, income, education) for a hierarchy that simplifies taking in the table (SWD ch. 5).
- **Where graphs beat tables.** In exercise 2.2 she shows one table of yearly meals served, then a heatmap, a bar graph and a line graph, and says "pretty much anything we do to visualize the data originally shown in table form... is going to make it more quickly understandable."
- She points readers to Few's *Show Me the Numbers* for table design (SWD ch. 2), so her table advice is largely a summary of Few; she adds the zebra and centring opinions and the heatmap and embedded-bar demonstrations.

## What this changes in `best-practices.md`

1. Knaflic is a **secondary** source for the table rules she shares with Few (borders, alignment, rounding, sort order, table-or-number). Count her as agreement with Few, not as an independent source.
2. New disagreements: zebra striping (Few allows, Knaflic recommends against), centred numbers (Knaflic sometimes, Few and Schwabish no).
3. New content: top-left reading order and left-justified headers; the rainbow-ranks heatmap caution; the heatmap legend requirement; the embedded-bars caveat about common baselines.

## Not verified

- No claim here is backed by a study she cites. The "faster visual system" statement is an assertion in a business book.
- The 2015 book's chapter pages beyond those named, the 2019 exercises on graphs, and her blog posts were not read.
