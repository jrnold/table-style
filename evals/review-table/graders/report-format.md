---
type: regex
pattern: '(#+\s*|\*\*)Verdict'
match: contains
target: last_message
---

The reply follows the skill's review report layout, starting with a Verdict section (a heading or a bold label).
