---
type: regex
pattern: 'rows\s*='
match: contains
target: { source: file, path: make_table.py }
---

Rows are formatted separately (`fmt_number(..., rows=...)`), so each row's precision follows its own SE (TNUM-1).
