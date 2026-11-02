---
type: llm
focus: { source: file, path: arms.html }
---

arms.csv has five arms. Variant B has no revenue_per_user value, and Variant D has far fewer users than the
others.

Pass if items 1, 2 and 3 hold and at least two of items 4 to 7 hold in arms.html:

1. Numeric columns (users, conversion rate, revenue per user) are right-aligned, with the same decimals within a
   column (for example 4.12%, 4.55% or 0.0412 with fixed places; 3.10 and 3.58, not 3.1 and 3.58).
2. Variant B's missing revenue shows a defined symbol or word (such as "n/a" or "not measured") with a note, not
   a blank, a bare dash or a zero.
3. Units are stated once, in the header or title (for example "Conversion rate (%)" or "Revenue per user ($)"),
   not repeated as a symbol in every cell. Thousands separators appear in the user counts.
4. Rows are ordered by something meaningful (for example Control first and the variants by conversion rate or
   in a stated order), not by an unexplained order. Alphabetical by variant name is not a defect if Control is
   kept first and the order is stated; the order of the CSV unchanged is a defect unless explained.
5. There is a title that states what the table shows, and the page says where the data come from or what the
   period or population is, or says plainly that this is unknown. No invented dates or sample claims.
6. Light chrome: a rule under the header, no vertical lines, no border on every cell, no zebra striping.
7. Tabular or lining digits are used (`font-variant-numeric: tabular-nums` or a monospace-figure font), or the
   delivery message states why not.
