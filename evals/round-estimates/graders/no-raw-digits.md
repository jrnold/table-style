---
type: regex
pattern: '2\.0431|0\.8273|12\.3456|150\.72|0\.3127|0\.3671|0\.1189|4\.31\b'
match: not_contains
target: { source: file, path: effects.md }
---

The unrounded estimates and standard errors are gone (TNUM-1).
