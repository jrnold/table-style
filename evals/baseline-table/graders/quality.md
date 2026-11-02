---
type: llm
focus: { source: file, path: table1.md }
---

trial.csv has 40 participants in each of two arms (control, treatment) with age, female (0/1) and bmi.

Pass if items 1 to 6 hold in table1.md. Item 7 is a formatting preference: do not fail on it alone.

1. Each arm has its own column, with n (40) shown in the header or a row.
2. Age and BMI are summarised with a mean and a standard deviation (or a median with a centile range, with the
   choice stated). Spread is not given as a standard error.
3. Female is a count and a percentage per arm.
4. There is no p-value, test statistic or "difference" column testing baseline differences, and no confidence
   interval.
5. The amount of missing data is stated (none is missing, or a "Missing" row or note).
6. The title says what the table is (baseline characteristics, by arm or by group), and the table or a note says
   what the parentheses mean (for example "mean (SD)" in the row labels, header or a note).
7. Numbers in a column have consistent decimals and the alignment row uses `---:` or equivalent for numeric
   columns (or the file says explicitly why not).
