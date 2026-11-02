---
type: regex
pattern: '[Pp][-\s]?value|\bp\s*[<=>]\s*0?\.|95\s*%\s*CI|confidence interval|\bSE\b|std\.?\s*err|standard error'
match: not_contains
target: { source: file, path: table1.md }
---

A baseline table has no significance tests, standard errors or confidence intervals (TNUM-7).
