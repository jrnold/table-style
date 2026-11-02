---
type: regex
pattern: '(?<![\d.])(?:38|120|9|480)\.0+(?!\d)|\.50?0(?!\d)|210\.50|55\.50|41\.50'
match: not_contains
target: { source: file, path: latency.md }
---

Entries are not padded with zeros the measurements lack: no `38.0`, `480.00`, `210.50` and so on (TLAY-2).
Rounding to a chosen precision is allowed, and so are the original values.
