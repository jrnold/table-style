---
tags: [build, python]
max_turns: 20
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---

effects.csv has the estimated treatment effect, its standard error and n for five metrics. Write make_table.py that
reads it and builds the results table for the paper with great_tables, saving the HTML to effects.html. Don't run it;
this machine has no network, so great_tables can't be installed here.
