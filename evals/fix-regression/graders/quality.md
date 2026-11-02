---
type: llm
focus: { source: file, path: models.html }
---

The source model is an OLS regression with coefficients for Treatment, Age, Prior purchases and an Intercept,
robust standard errors, N = 1204 and R2 about 0.31.

Pass only if all of these hold in models.html:

1. Each coefficient has its standard error directly below it (or beside it) in parentheses; the SE is not in a
   separate "SE" column with five decimals.
2. Coefficients and SEs are rounded by each row's own SE (the uncertainty sets the digits). By the PDG rule
   the expected values are Treatment 0.8 (0.4), Age -0.012 (0.005), Prior purchases 0.21 (0.06) and Intercept
   2.4 (0.5). Keeping two digits of every SE instead (0.83 (0.37), -0.012 (0.005), 0.215 (0.059), 2.40 (0.51))
   is acceptable if applied consistently. Fixed two or three decimals for every row regardless of SE, or the
   original five decimals, fail. Shorter rows may be padded with whitespace; trailing zeros added only to equalize
   decimals are a mild defect. The table or a note says the rounding rule or how to read the parentheses.
3. Numeric cells are right-aligned (CSS `text-align: right`, or a numeric class that does it), and tabular or
   lining figures are used or at least not contradicted.
4. N and R2 appear, set apart from the coefficients by a rule or white space.
5. The table has a title or caption that says what the table shows and the outcome, and there is a note defining
   the standard errors (robust) and, if asterisks are used, the significance levels.
6. The p-value 0.0000 is not reproduced as "0.0000" (it is shown as "<0.001", or p-values are dropped in favour
   of asterisks or intervals).
7. There are no vertical rules and no border on every cell.
8. No numbers are invented: nothing beyond what models.md gives, except that rounding is allowed.
