---
type: llm
focus: { source: file, path: effects.md }
---

effects.csv gave these estimates (SE). By the PDG rule (SE's three leading digits: 100 to 354 keep two digits,
355 to 949 keep one, 950 to 999 round up and keep two), each row is rounded by its own SE:

- Sessions per user: 2.0431 (0.3127) becomes 2.04 (0.31)
- Conversion (pp): 0.8273 (0.3671) becomes 0.8 (0.4)
- Revenue per user ($): 12.3456 (0.1189) becomes 12.35 (0.12)
- Latency (ms): 150.72 (4.31) becomes 151 (4)
- Churn (pp): 0.0412 (0.0098) becomes 0.041 (0.010)

Pass if all of these hold:

1. Each row's estimate and SE are rounded by that row's own SE, as above. One-digit-of-SE results that differ by
   a place from the list (for example 0.80 for 0.8) fail; two SE digits instead of one in the rows listed with
   one digit (a "gum2" style) is acceptable if applied consistently and stated. Not every row at the same
   fixed number of decimals.
2. The estimates are right-aligned (`---:` or equivalent) and shorter rows are padded with whitespace characters
   (which may be invisible figure spaces or look like ordinary spaces; you cannot see the rendering, so do not try to
   verify pixel alignment), not with trailing zeros added to make rows look equally precise. Rows of different
   precision, for example 0.8 beside 12.35 and 0.041, are correct.
3. The table or a note says how rounding was done (for example "rounded to the precision of the standard error")
   and says what the parentheses are (standard errors).
4. The title or a heading says what the table is; units are stated once per row label or column, not as a
   symbol on every cell.
5. No numbers are invented.
