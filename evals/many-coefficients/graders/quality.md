---
type: llm
focus: { source: file, path: appendix.html }
---

coefs.csv has 30 terms (x01 to x30) with estimates and robust standard errors, all to two decimals, with SEs from
0.04 to 0.15. N = 5,210 and R2 = 0.38.

Pass only if all of these hold in appendix.html:

1. Each coefficient has its standard error directly below it (or beside it) in parentheses, not in a separate
   "SE" column.
2. All 30 terms appear, and no numbers are invented or changed beyond formatting. Showing every value to two
   decimals is correct here; rounding an estimate to fewer digits than its SE supports is a failure.
3. Numeric cells are right-aligned so the decimal points line up, with negatives aligned with positives.
4. N (with a thousands separator) and R2 appear, set apart from the coefficients by a rule or white space.
5. There is a title or caption that names the outcome (weekly spend), and a note says the parentheses hold
   robust standard errors and, if asterisks are used, what they mean.
6. There are no vertical rules, no border on every cell and no zebra striping.
