---
type: regex
pattern: '0\.82734|0\.36712|0\.01201|0\.00455|0\.21458|0\.05903|2\.40115|0\.51277'
match: not_contains
target: { source: file, path: models.html }
---

Five-decimal values are gone (TNUM-1).
