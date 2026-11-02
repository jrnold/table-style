---
type: regex
pattern: '<th[^>]*scope\s*=|<th[^>]*>'
match: contains
target: { source: file, path: models.html }
---

The table uses real header cells (TACC-1).
