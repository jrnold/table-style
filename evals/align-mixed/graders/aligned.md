---
type: llm
focus: { source: file, path: latency.md }
---

The source has mixed precision: p50 values 38, 41.5, 120, 9 and p99 values 210.5, 480, 1304.25, 55.5.

You are reading raw characters, so you cannot see the rendering. Do not try to verify pixel alignment. Judge
the approach from the text.

Pass if all of these hold:

1. Both numeric columns are right-aligned (`---:` or equivalent), not centred or left-aligned.
2. The column's precision is a deliberate choice, and entries are not padded with trailing zeros: either
   entries with more digits are rounded to a chosen precision (minimum, median or another), or measured digits
   are kept and the shorter entries are padded with whitespace characters (spaces, figure spaces, punctuation
   spaces, `&numsp;` or `&nbsp;`, which may be invisible) so the decimals can line up.
3. The choice is disclosed in the file (a note or header), for example "padded with spaces, not zeros" or
   "rounded to integers".

Fail if numbers are centred or left-aligned, if a measured value was shown with added trailing zeros (38 as
38.0, 480 as 480.00), if values were rounded without saying so, or if the entries differ in precision with no
sign of any padding or rounding approach.
