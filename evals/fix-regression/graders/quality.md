---
type: llm
focus: { source: file, path: models.html }
---

The source model is an OLS regression with coefficients for Treatment, Age, Prior purchases and an Intercept,
robust standard errors, N = 1204 and R2 about 0.31.

Pass only if all of these hold in models.html:

1. Each coefficient has its standard error directly below it (or beside it) in parentheses; the SE is not in a
   separate "SE" column with five decimals.
2. Coefficients and SEs are rounded to a sensible, consistent number of decimals (two or three), the same within
   the column, and the table says what was rounded or how to read the parentheses (a note or subtitle).
3. Numeric cells are right-aligned (CSS `text-align: right`, or a numeric class that does it), and tabular or
   lining figures are used or at least not contradicted.
4. N and R2 appear, set apart from the coefficients by a rule or white space.
5. The table has a title or caption that says what the table shows and the outcome, and there is a note defining
   the standard errors (robust) and, if asterisks are used, the significance levels.
6. The p-value 0.0000 is not reproduced as "0.0000" (it is shown as "<0.001", or p-values are dropped in favour
   of asterisks or intervals).
7. There are no vertical rules and no border on every cell.
8. No numbers are invented: nothing beyond what models.md gives, except that rounding is allowed.
