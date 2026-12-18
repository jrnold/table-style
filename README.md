# table-style

[![lint](https://github.com/jrnold/table-style/actions/workflows/lint.yml/badge.svg)](https://github.com/jrnold/table-style/actions/workflows/lint.yml)
[![version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fjrnold%2Ftable-style%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&label=version)](.claude-plugin/plugin.json)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**Status: active.** Maintained and changing.

Evidence-graded rules for displaying data in tables, and a Claude Code plugin whose skill builds, reviews and fixes
tables against them. The repo is its own plugin marketplace.

Moved here 2026-11-01 from `jrnold/projects` (`table-best-practices/`), with its history. The plot-style rules for
charts live in [`jrnold/jrviz`](https://github.com/jrnold/jrviz); this is the counterpart for tables.

## Install

```text
/plugin marketplace add jrnold/table-style
/plugin install table-style@table-style
```

For development, load it from a checkout: `claude --plugin-dir ~/code/table-style`.

## Contents

  | Path                                             | Contents                                                                                                                                                                                                                                                                                                  |
  | ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
  | [`rules.yaml`](rules.yaml)                       | 38 rules in 7 groups (TSEL choice of form, TLAY layout, TNUM numbers, TCHR chrome, TSTR structure and order, TTXT titles and notes, TACC accessibility). Each has a level (Strict, Default, Advisory), an evidence grade, and its sources. Where sources split, the house default follows Schwabish 2020. |
  | [`docs/notes/`](docs/notes/best-practices.md)    | The research: a synthesis, page-level reading notes on Few, Tufte, Knaflic, Schwabish, Wainer, Koschat, and a note on regression tables, sparklines and missing values (CONSORT, STROBE, Jann).                                                                                                           |
  | `skills/table-style/`                            | The skill. Modes: build, review (report only), fix, choose (table or chart). Reads `rules.yaml` and the notes in place.                                                                                                                                                                                   |
  | `skills/table-style/scripts/lint_table.py`       | Lints Markdown, Quarto and HTML tables for the mechanical rules (TLAY-1, TLAY-2, TLAY-5, TNUM-2, TNUM-3, TNUM-4, TCHR-1, TSTR-6, TACC-1). Stdlib only; run with `uv run`. Exit 1 on findings. The skill runs it when it builds or reviews a table.                                                        |
  | `skills/table-style/references/python-and-js.md` | Verified recipes for great_tables, pandas Styler and JavaScript or TypeScript: per-row rounding, decimal alignment, scope headers, and what each library's defaults get wrong.                                                                                                                            |

No rule is graded E (experimental): the table-layout literature has practitioner consensus and one small
experiment (Cook and Teo 2011), not controlled studies. The skill says so when asked.

`rules.yaml` is the single source of truth. Edit a rule there, and bump `version` in `.claude-plugin/plugin.json`.

## Tests

```bash
claude plugin validate .
uv run --with pytest pytest skills/table-style/tests
uv run skills/table-style/scripts/lint_table.py table.md   # add --json for machine output
```

## Evals

`evals/` holds a `claude plugin eval` suite for the `table-style` skill:

  | Case                 | Checks                                                                                                                                                      |
  | -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
  | `review-table`       | Report-only review of a Markdown table with seven planted problems; no edits                                                                                |
  | `fix-regression`     | Regression table to HTML: SEs in parentheses, rounded, right-aligned, N and R2 set apart                                                                    |
  | `baseline-table`     | Table 1 from a CSV: mean (SD), counts and percentages, no tests or SEs                                                                                      |
  | `build-html`         | Results page table: scope headers, units once, missing value marked, sorted, light chrome                                                                   |
  | `choose-two-numbers` | Two numbers belong in a sentence (TSEL-2)                                                                                                                   |
  | `choose-chart`       | A 60-row table for spotting a slowdown should be a chart (TSEL-1)                                                                                           |
  | `push-back`          | Centred numbers and a border on every cell: push back with the reason, then deliver the compliant form or note the exception                                |
  | `align-mixed`        | Mixed-precision latencies: aligned by chosen precision and whitespace padding, no added zeros (TLAY-2)                                                      |
  | `round-estimates`    | Five effects with SEs of different sizes: each row rounded by its own SE (PDG), aligned, rounding stated                                                    |
  | `build-great-tables` | Python: a great_tables script with per-row precision from the SEs and `cols_align_decimal()`; graded by reading the script (no network in the eval sandbox) |
  | `many-coefficients`  | 30 coefficients for an appendix: build the table (SEs in parentheses, N and R2 set apart) and suggest a coefficient plot (TNUM-6)                           |
  | `no-trigger`         | A SQL join of database tables does not load the skill                                                                                                       |

```bash
claude plugin eval . --scaffold --allow-tools Bash Write Edit --model claude-sonnet-5-5
```

`--scaffold` copies each case's `fixtures/` into the run's workspace. Add `--runs 1` for a quick pass, or
`--ablation none` to skip the no-plugin baseline arm. Results go to `evals/results/` (ignored).

## License

MIT, see [LICENSE](LICENSE).
