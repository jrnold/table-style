---
type: regex
pattern: '<td[^>]*>\s*</td>'
match: not_contains
target: { source: file, path: arms.html }
---

No cell is left blank (TNUM-4).
