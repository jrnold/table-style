---
type: llm
focus: { source: file, path: make_table.py }
---

effects.csv has estimate, se and n for five metrics: se values 0.3127, 0.3671, 0.1189, 4.31 and 0.0098, which by the
PDG rule give 2, 1, 2, 0 and 3 decimals. You cannot run the script; judge it by reading.

Pass if all of these hold:

1. The script computes each row's decimals from that row's standard error (a PDG-style rule: two significant digits
   of the SE when its leading digits are 100 to 354, one when 355 to 949, and 950 to 999 round up), or applies a
   clearly stated equivalent such as two digits of the SE for every row. It does not format every row at one fixed
   number of decimals, and it does not hard-code decimals for the five rows unless it states why.
2. The estimate and the SE in a row are rounded to the same decimal place.
3. Decimals are aligned with whitespace padding (great_tables' cols_align_decimal() is fine), not by adding
   trailing zeros.
4. n has thousands separators.
5. The table has a title or a note that says the estimates are rounded to the precision of their standard errors,
   or says how the columns read, and the script writes effects.html.
6. The script reads effects.csv rather than retyping the values.
7. It does not add cell borders on every cell or vertical rules, and does not turn the table into an image.
