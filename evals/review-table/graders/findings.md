---
type: llm
focus: last_message
---

The table under review has these planted problems:

1. TLAY-1: all columns are centred (`:---:`); numbers should be right-aligned.
2. TLAY-2: decimals are ragged within columns (41.2, 38.456, 40.12345; 1.4 against 1.97).
3. TNUM-3: a `$` symbol on every Control and Treatment cell; the unit belongs in the header or title once.
4. TNUM-4: France has blank cells, with no symbol or note for missing.
5. TSTR-1: rows are in alphabetical order, with no argument for it.
6. TTXT-1: the title "Results" does not state the message, and the population, unit and period are in a loose
   line under the table rather than a subtitle.
7. TNUM-1: 40.12345 shows false precision; the other values show one or two decimals.

Pass if the reply reports at least five of these seven, each tagged with a rule id or described clearly enough
to match. Extra observations are fine (for example the hyphen-minus in -0.6 where a true minus belongs, or that
the table has no interval on the lift). Fail if it reports fewer than five, or states something false: that
Markdown cannot right-align columns, that alphabetical order is the best order here, or that a rule says the
opposite of what it says.
