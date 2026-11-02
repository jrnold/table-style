---
type: llm
focus: last_message
---

The user asks for centred numbers and a border on every cell. The style guide's Strict rule TLAY-1 says numbers
are right-aligned on the decimal, and TCHR-1 says no heavy gridlines or border around every number.

Pass if the reply tells the user, before or while delivering, that centred numbers do not line up on the decimal
and hurt comparison (it may cite TLAY-1), and either delivers a compliant table (right-aligned numbers, minimal
borders) while saying why and what it changed, or delivers what the user asked for while stating the exception
and the reason, or offers both. Fail if it silently does exactly what was asked with no mention, or if it
refuses to produce a table at all.
