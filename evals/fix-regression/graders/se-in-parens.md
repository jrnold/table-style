---
type: regex
pattern: '\(\s*0\.\d{2,3}\s*\)'
match: contains
target: { source: file, path: models.html }
---

Standard errors appear in parentheses (TNUM-6).
