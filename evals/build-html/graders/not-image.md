---
type: regex
pattern: '<img|background-image|data:image'
match: not_contains
target: { source: file, path: arms.html }
---

The table is markup, not an image (TACC-1).
