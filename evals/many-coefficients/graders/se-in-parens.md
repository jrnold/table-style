---
type: regex
pattern: '\(\s*(?:<[^>]+>\s*)*0\.\d+'
match: contains
target: { source: file, path: appendix.html }
---

Standard errors appear in parentheses (TNUM-6). The closing parenthesis may sit in its own span, since the guide
hangs it to the right.
