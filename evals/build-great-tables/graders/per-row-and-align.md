---
type: regex
pattern: "cols_align_decimal"
match: contains
target: { source: file, path: make_table.py }
---

great_tables aligns the decimals itself with cols_align_decimal() (TLAY-2), which pads with whitespace, not zeros.
