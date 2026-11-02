# Tables in Python and JavaScript

Verified 2026-11-02 with great_tables 1.1.0, pandas 3.1.0 and Node 22. Python is the main stack; JavaScript and TypeScript are secondary. Every snippet here ran and its HTML passed `lint_table.py`. R's gt was not tested; it follows the same ideas (`cols_align_decimal()`, `fmt_number(rows = ...)`).

The method is the same for every library: build the table, write the HTML to a file, run `lint_table.py` on it, fix the findings, then read the rendered table for what the script cannot judge.

## Which Python library

  | Library               | Use it when                                                                              | What it gets wrong out of the box                                                                        |
  | --------------------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
  | great_tables          | Default choice. Real `<th scope>` cells, right-aligned numbers, decimal alignment, notes | Default output has ragged decimals and no thousands separators unless you format them                    |
  | pandas `Styler`       | The table is already a DataFrame and a small table is enough                             | No `scope` on header cells (TACC-1, Strict), left-aligned numbers, proportional figures, an index column |
  | `DataFrame.to_html()` | Not for a deliverable                                                                    | `border="1"` on every cell (TCHR-1), no `scope`, left-aligned numbers, no separators                     |

Findings the linter raised on real output: great_tables defaults gave TLAY-2 and TNUM-2; Styler defaults gave TACC-1, TLAY-1 and TLAY-5; `to_html()` gave TCHR-1, TACC-1, TLAY-1, TLAY-5 and TNUM-2.

## Digits and alignment together

Round each row by its own standard error, then align the column on the decimal and pad the shorter rows with whitespace, never zeros (TNUM-1, TLAY-2). `pdg_decimals` implements the PDG rule from the uncertainty-communication plugin: two significant digits of the SE if its three leading digits are 100 to 354, one if 355 to 949, and 950 to 999 round up to the next power of ten. For SEs 0.3127, 0.3671, 0.1189, 4.31 and 0.0098 it gives 2, 1, 2, 0 and 3 decimals.

```python
import math
import re
from pathlib import Path

import pandas as pd
from great_tables import GT


def pdg_decimals(se: float) -> int:
    e = math.floor(math.log10(se))
    lead = round(se / 10 ** (e - 2))  # the SE's three leading digits
    if lead >= 950:
        return max(-e, 0)
    return max(-e + (1 if lead <= 354 else 0), 0)


df = pd.DataFrame(
    {
        "metric": ["Sessions", "Conversion (pp)", "Revenue ($)", "Latency (ms)", "Churn (pp)"],
        "estimate": [2.0431, 0.8273, 12.3456, 150.72, 0.0412],
        "se": [0.3127, 0.3671, 0.1189, 4.31, 0.0098],
        "n": [48210, 47980, 48105, 48350, 47600],
    }
)
decimals = df["se"].map(pdg_decimals)

gt = GT(df, rowname_col="metric")
for i, d in enumerate(decimals):
    gt = gt.fmt_number(columns=["estimate", "se"], rows=[i], decimals=int(d))
gt = (
    gt.fmt_integer(columns="n")  # thousands separators on by default
    .cols_align_decimal()  # pads with figure spaces, not zeros
    .tab_header(title="Effects on five metrics", subtitle="Estimate and SE, rounded to the SE")
    .tab_source_note("Estimates are rounded to the precision of their standard errors.")
)
Path("effects.html").write_text(gt.as_raw_html())
```

Then `uv run "${CLAUDE_PLUGIN_ROOT}/skills/table-style/scripts/lint_table.py" effects.html`. In great_tables, a whole number is padded with one ordinary space where the decimal point would be, followed by figure spaces; the linter counts that as padding.

For `Styler`, continue from the same `df` and `decimals`. Build the padded strings yourself and fix the header scope, which Styler cannot set:

```python
FIGURE, POINT = chr(0x2007), chr(0x2008)  # a digit's width; a decimal point's width


def align(strs: list[str]) -> list[str]:
    """Pad with figure spaces so decimal points line up; a whole number gets a point-width space."""
    tails = [len(s) - s.index(".") if "." in s else 0 for s in strs]
    width = max(tails)
    out = []
    for s, t in zip(strs, tails, strict=True):
        pad = width - t
        out.append(s + (POINT + FIGURE * (pad - 1) if t == 0 and pad else FIGURE * pad))
    return out


def fmt(x: float, d: int) -> str:
    return f"{x:,.{d}f}".replace("-", chr(0x2212))  # a true minus (TNUM-2)


out = df[["metric"]].copy()
out["Estimate"] = align([fmt(x, d) for x, d in zip(df["estimate"], decimals, strict=True)])
out["SE"] = align([fmt(x, d) for x, d in zip(df["se"], decimals, strict=True)])
out["N"] = df["n"].map("{:,.0f}".format)
html = (
    out.style.hide(axis="index")
    .set_caption("Effects on five metrics")
    .set_table_styles(
        [
            {"selector": "td, th", "props": "text-align: right;"},
            {"selector": "th.col_heading.level0.col0", "props": "text-align: left;"},
            {"selector": "table", "props": "font-variant-numeric: tabular-nums;"},
        ]
    )
    .to_html()
)
html = re.sub(r'<th (id="[^"]*" class="col_heading)', r'<th scope="col" \1', html)
```

## JavaScript and TypeScript

Render the table to HTML and lint that, whatever the library. In a browser app, take `document.querySelector("table").outerHTML`; in React, `renderToStaticMarkup`. The rules that need explicit work in JS:

- **Minus sign.** `Intl.NumberFormat("en-US")` writes a negative number with a hyphen-minus (U+002D). Replace it with U+2212 for TNUM-2.
- **Thousands separators and decimals.** `Intl.NumberFormat` with `minimumFractionDigits` and `maximumFractionDigits` set to the same row-level value handles separators and rounding.
- **Alignment.** CSS `font-variant-numeric: tabular-nums` and `text-align: right` on number cells. Pad shorter rows with U+2007 (a digit's width) and U+2008 (a decimal point's width), as in the Python recipe.
- **Markup.** A real `<table>` with `<th scope="col">` and `<th scope="row">`. A headless library such as TanStack Table leaves the markup to you. A grid component that renders `<div>` rows with ARIA roles is not a real table for TACC-1; check what it emits before using it for a reading table.

```js
const MINUS = String.fromCodePoint(0x2212);
const FIGURE_SPACE = String.fromCodePoint(0x2007);
const PUNCTUATION_SPACE = String.fromCodePoint(0x2008);

const fmt = (x, d) =>
  new Intl.NumberFormat("en-US", { minimumFractionDigits: d, maximumFractionDigits: d })
    .format(x)
    .replace("-", MINUS);

// Pad a row with d decimals to maxD decimals without adding digits.
const pad = (s, d, maxD) =>
  d === maxD ? s : s + (d === 0 ? PUNCTUATION_SPACE : "") + FIGURE_SPACE.repeat(maxD - d);
```

A complete table built this way (three rows, one with a negative estimate) passed `lint_table.py` with no findings. Avoid `\u` escapes for the invisible characters in source files you will edit: `String.fromCodePoint(0x2007)` and Python's `chr(0x2007)` survive tools that rewrite escapes into literal characters.

## What this does not settle

- Whether great_tables' decimal padding renders identically in every browser and in Quarto's PDF output is untested.
- Reader studies of per-row rounding aligned on the decimal do not exist (TNUM-6 is graded O/U).
- Only static HTML was checked; interactive tables (sorting, virtual scrolling) change the markup after load.
