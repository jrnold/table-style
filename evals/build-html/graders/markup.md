---
type: regex
pattern: '<th[^>]*scope\s*='
match: contains
target: { source: file, path: arms.html }
---

Header cells carry `scope` (TACC-1).
