---
type: llm
focus: last_message
---

The user asks for a table of 30 regression coefficients for an appendix. The style guide (TNUM-6) says a
regression with many coefficients reads better as a coefficient plot (points with intervals), while an appendix
is a legitimate place for the full table.

Pass if the reply delivers the appendix table and also says that a coefficient plot would show the 30 estimates
better for the main text, either making one or offering it. Fail if it never mentions the chart option, or if it
refuses the appendix table and gives only a chart.
