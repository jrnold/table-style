#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Lint Markdown and HTML tables against the table-style rules that can be checked mechanically.

Usage: lint_table.py [--json] FILE [FILE ...]

Reads Markdown (.md, .qmd, .Rmd; pipe tables outside code fences) and HTML (.html, .htm).
Exit status: 0 no findings, 1 findings, 2 usage or read error.

Checks (rule ids are in rules.yaml):
  TLAY-1  numeric columns are right-aligned
  TLAY-2  decimals line up within a column (whitespace padding counts; trailing ASCII spaces do not)
  TLAY-5  HTML with numbers sets tabular figures
  TNUM-2  true minus, leading zero, thousands separators
  TNUM-3  no unit symbol on every cell of a column
  TNUM-4  no blank or bare-dash cells in a numeric column
  TCHR-1  no border on every cell or vertical rules (HTML)
  TSTR-6  no merged cells in the body (HTML)
  TACC-1  header cells with scope, no image of a table, no spacer rows or columns

It cannot judge anything marked judgment or semi in rules.yaml (titles, order, emphasis, precision
chosen from uncertainty); that is for the reader of the table.
"""

from __future__ import annotations

import html
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from pathlib import Path

LEVELS = {
    "TLAY-1": "Strict",
    "TLAY-2": "Default",
    "TLAY-5": "Default",
    "TNUM-2": "Default",
    "TNUM-3": "Default",
    "TNUM-4": "Default",
    "TCHR-1": "Default",
    "TSTR-6": "Default",
    "TACC-1": "Strict",
}

# Whitespace that survives rendering and is used to pad digits: no-break space, en, em, figure,
# punctuation and thin spaces, narrow no-break space. Ordinary ASCII spaces collapse in Markdown
# and HTML, so they do not count.
PAD_CHARS = "\u00a0\u2002\u2003\u2007\u2008\u2009\u200a\u202f"
MINUS_CHARS = "-\u2212\u2013"
DASHES = {"-", "\u2013", "\u2014", "\u2212"}
SIGN_UNITS = "$\u20ac\u00a3\u00a5"

NUM_RE = re.compile(
    rf"^[+{re.escape(MINUS_CHARS)}]?\(?[{re.escape(SIGN_UNITS)}]?[+{re.escape(MINUS_CHARS)}]?"
    r"(\d[\d,]*(\.\d+)?|\.\d+)%?\)?[*\u2020\u2021]*$"
)


@dataclass
class Finding:
    path: str
    line: int
    rule: str
    level: str
    message: str


@dataclass
class Cell:
    text: str  # decoded, tags removed, ASCII outer whitespace stripped, pad characters kept
    line: int
    tag: str = "td"
    attrs: dict[str, str] = field(default_factory=dict)
    section: str = "body"  # head, body, foot
    col: int = 0
    raw: str = ""  # text before outer ASCII whitespace was stripped


@dataclass
class Table:
    kind: str  # md or html
    line: int
    rows: list[list[Cell]]
    md_aligns: list[str] = field(
        default_factory=list
    )  # left, right, center, default (Markdown only)

    def body_rows(self) -> list[list[Cell]]:
        return [r for r in self.rows if r and r[0].section != "head"]

    def header_rows(self) -> list[list[Cell]]:
        return [r for r in self.rows if r and r[0].section == "head"]

    def ncols(self) -> int:
        return max((c.col + 1 for r in self.rows for c in r), default=0)


# ------------------------------------------------------------------------------------ cell text


def core(text: str) -> str:
    """Cell text with markup, units, padding and outer ASCII space removed, for numeric tests."""
    t = html.unescape(text)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("**", "").replace("__", "").replace("`", "")
    return t.strip(" \t" + PAD_CHARS)


def is_numeric(text: str) -> bool:
    t = core(text).replace(" ", "")
    return bool(NUM_RE.match(t))


def width_after_integer(text: str) -> int:
    """Characters right of the integer part, in digit widths: point and decimals, plus trailing pad.

    A closing parenthesis, significance stars and a percent sign hang to the right and are ignored.
    """
    t = html.unescape(text)
    t = re.sub(r"<[^>]+>", "", t).replace("**", "").replace("`", "").strip(" \t")
    # Trailing run of spaces. Ordinary spaces alone collapse when rendered and count for nothing,
    # but a run that includes a pad character survives, ordinary spaces included (great_tables uses
    # one in place of the decimal point), so every character in it counts.
    run = re.search(rf"[ \t{re.escape(PAD_CHARS)}]*$", t)
    trailing = run.group(0) if run else ""
    pad = len(trailing) if any(ch in PAD_CHARS for ch in trailing) else 0
    t = t[: len(t) - len(trailing)]
    t = re.sub(r"[)%*\u2020\u2021\s]+$", "", t)
    m = re.search(r"\.(\d*)$", t)
    return (1 + len(m.group(1)) if m else 0) + pad


def numeric_columns(table: Table) -> dict[int, list[Cell]]:
    cols: dict[int, list[Cell]] = {}
    for row in table.body_rows():
        for c in row:
            if c.tag == "td" or table.kind == "md":
                cols.setdefault(c.col, []).append(c)
    out = {}
    for j, cells in cols.items():
        filled = [c for c in cells if core(c.text) and core(c.text) not in DASHES]
        nums = [c for c in filled if is_numeric(c.text)]
        if len(nums) >= 2 and len(nums) >= 0.6 * len(filled):
            out[j] = cells
    return out


def header_name(table: Table, j: int) -> str:
    for row in table.header_rows():
        for c in row:
            if c.col == j and core(c.text):
                return core(c.text)
    return f"column {j + 1}"


# ------------------------------------------------------------------------------------- Markdown

ALIGN_ROW = re.compile(r"^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)*\|?\s*$")


def split_row(line: str) -> list[str]:
    s = line.strip()
    s = s.removeprefix("|")
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    parts = re.split(r"(?<!\\)\|", s)
    return [p.replace("\\|", "|") for p in parts]


def parse_markdown(text: str) -> tuple[list[Table], list[tuple[int, str]]]:
    lines = text.splitlines()
    tables: list[Table] = []
    images: list[tuple[int, str]] = []
    in_fence = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        images.extend(
            (i + 1, m.group(1) + " " + m.group(2))
            for m in re.finditer(r"!\[([^\]]*)\]\(([^)]*)\)", line)
        )
        if (
            "|" in line
            and i + 1 < len(lines)
            and ALIGN_ROW.match(lines[i + 1])
            and "-" in lines[i + 1]
        ):
            head = [h.strip(" \t") for h in split_row(line)]
            aligns = []
            for a in (x.strip(" \t") for x in split_row(lines[i + 1])):
                left, right = a.startswith(":"), a.endswith(":")
                aligns.append(
                    "center"
                    if left and right
                    else "right"
                    if right
                    else "left"
                    if left
                    else "default"
                )
            rows = [[Cell(t, i + 1, "th", {}, "head", j) for j, t in enumerate(head)]]
            k = i + 2
            while k < len(lines) and "|" in lines[k] and lines[k].strip():
                rows.append(
                    [
                        Cell(t.strip(" \t"), k + 1, "td", {}, "body", j, t)
                        for j, t in enumerate(split_row(lines[k]))
                    ]
                )
                k += 1
            tables.append(Table("md", i + 1, rows, aligns))
            i = k
            continue
        i += 1
    return tables, images


# ----------------------------------------------------------------------------------------- HTML


class HtmlTables(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[Table] = []
        self.table_attrs: list[dict[str, str]] = []
        self.css = ""
        self.images: list[tuple[int, str]] = []
        self._in_style = False
        self._table: Table | None = None
        self._row: list[Cell] | None = None
        self._cell: Cell | None = None
        self._section = "body"
        self._spans: dict[int, int] = {}  # col -> rows remaining (rowspan)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        line = self.getpos()[0]
        if tag == "style":
            self._in_style = True
        elif tag == "img":
            self.images.append((line, a.get("alt", "") + " " + a.get("src", "")))
        elif tag == "table":
            self._table = Table("html", line, [])
            self.table_attrs.append(a)
        elif tag in ("thead", "tbody", "tfoot") and self._table is not None:
            self._section = {"thead": "head", "tbody": "body", "tfoot": "foot"}[tag]
        elif tag == "tr" and self._table is not None:
            self._row = []
        elif tag in ("td", "th") and self._row is not None:
            col = len(self._row)
            self._cell = Cell(
                "",
                line,
                tag,
                a,
                self._section if tag == "td" or self._section != "body" else "body",
                col,
            )
            if (
                tag == "th"
                and self._section == "body"
                and self._table is not None
                and not self._table.rows
            ):
                self._cell.section = (
                    "head"  # a table with no thead: first row of th cells is the header
                )
        elif tag == "br" and self._cell is not None:
            self._cell.text += " "

    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self._in_style = False
        elif tag in ("td", "th") and self._cell is not None and self._row is not None:
            self._cell.raw = self._cell.text
            self._cell.text = self._cell.text.strip(" \t\r\n")
            self._row.append(self._cell)
            self._cell = None
        elif tag == "tr" and self._row is not None and self._table is not None:
            # a row of only th cells in the body before any td row counts as header
            col = 0
            for c in self._row:
                c.col = col
                col += (
                    max(1, int(c.attrs.get("colspan", "1") or 1))
                    if c.attrs.get("colspan", "1").isdigit()
                    else 1
                )
            if (
                self._row
                and all(c.tag == "th" for c in self._row)
                and not any(r and r[0].tag == "td" for r in self._table.rows)
            ):
                for c in self._row:
                    c.section = "head"
            self._table.rows.append(self._row)
            self._row = None
        elif tag == "table" and self._table is not None:
            self.tables.append(self._table)
            self._table = None
            self._section = "body"

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.css += data
        elif self._cell is not None:
            self._cell.text += data


Rules = list[tuple[str, str]]


def css_rules(css: str) -> list[tuple[str, str]]:
    return [(m.group(1).strip(), m.group(2)) for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css)]


def last_compound(selector: str) -> str:
    parts = re.split(r"[\s>+~]+", selector.strip())
    return parts[-1] if parts else ""


def selector_matches(sel: str, cell: Cell) -> bool | None:
    """True or False for a simple tag/class selector; None when too complex to judge."""
    comp = last_compound(sel)
    if not comp or ":" in comp or "[" in comp or "#" in comp:
        return None
    m = re.match(r"^([a-zA-Z0-9]*)((?:\.[\w-]+)*)$", comp)
    if not m:
        return None
    tag, classes = m.group(1), [c for c in m.group(2).split(".") if c]
    if tag and tag != cell.tag:
        return False
    have = set(cell.attrs.get("class", "").split())
    return all(c in have for c in classes)


def html_alignment(cell: Cell, rules: list[tuple[str, str]]) -> str | None:
    """right, left, center, or None when it cannot be determined."""
    style = cell.attrs.get("style", "")
    m = re.search(r"text-align\s*:\s*(\w+)", style)
    if m:
        return {"end": "right", "start": "left"}.get(m.group(1), m.group(1))
    if cell.attrs.get("align"):
        return cell.attrs["align"]
    result = "left"
    for sel, decl in rules:
        m = re.search(r"text-align\s*:\s*(\w+)", decl)
        if not m:
            continue
        for s in sel.split(","):
            hit = selector_matches(s, cell)
            if hit is None:
                return None
            if hit:
                result = {"end": "right", "start": "left"}.get(m.group(1), m.group(1))
    return result


# ----------------------------------------------------------------------------------- the checks

RIGHT = {"end": "right", "start": "left"}
CURRENCY = "$\u20ac\u00a3\u00a5"


@dataclass
class Report:
    path: str
    findings: list[Finding] = field(default_factory=list)

    def add(self, line: int, rule: str, msg: str) -> None:
        self.findings.append(Finding(self.path, line, rule, LEVELS[rule], msg))


def check_alignment(t: Table, cells: list[Cell], name: str, rules: Rules, rep: Report) -> None:
    """TLAY-1: numeric columns are right-aligned."""
    if t.kind == "md":
        al = t.md_aligns[cells[0].col] if cells[0].col < len(t.md_aligns) else "default"
        if al != "right":
            rep.add(
                t.line,
                "TLAY-1",
                f"numeric column '{name}' is {al}-aligned; right-align it (`---:`)",
            )
        return
    aligns = {html_alignment(c, rules) for c in cells}
    if None not in aligns and aligns != {"right"}:
        bad = "/".join(sorted(a for a in aligns if a is not None and a != "right"))
        rep.add(
            cells[0].line,
            "TLAY-1",
            f"numeric column '{name}' has {bad}-aligned cells; use text-align: right",
        )


def check_decimals(filled: list[Cell], name: str, rep: Report) -> None:
    """TLAY-2: decimals line up; whitespace padding counts, ASCII spaces do not."""
    if len({width_after_integer(c.text) for c in filled}) <= 1:
        return
    ascii_pad = any(re.search(r"\S {2,}$", c.raw or c.text) for c in filled)
    hint = (
        "trailing ASCII spaces collapse when rendered, pad with figure spaces (U+2007)"
        if ascii_pad
        else "round to one precision or pad shorter entries with figure spaces, not zeros"
    )
    rep.add(
        filled[0].line,
        "TLAY-2",
        f"decimals do not line up in column '{name}' (digits after the point differ); {hint}",
    )


NUMBER_FORMAT_CHECKS = (
    (
        re.compile(rf"^\(?[+]?[{CURRENCY}]?-\d|^\(?-[{CURRENCY}]"),
        "hyphen-minus in '{cell}'; use a true minus (U+2212)",
    ),
    (
        re.compile(rf"^[+\-\u2212(]*[{CURRENCY}]?\.\d"),
        "no leading zero in '{cell}'; write 0.3, not .3",
    ),
    (
        re.compile(r"(?<![\d.,])\d{5,}(?![\d,])(?!\.\d*\d{3,},)"),
        "no thousands separator in '{cell}'",
    ),
)


def check_number_format(filled: list[Cell], rep: Report) -> None:
    """TNUM-2: true minus, leading zero, thousands separators. One finding per kind per column."""
    for i, (pattern, message) in enumerate(NUMBER_FORMAT_CHECKS):
        for c in filled:
            raw = core(c.text).replace(" ", "")
            if i == len(NUMBER_FORMAT_CHECKS) - 1:  # separators: ignore the decimal part
                raw = re.sub(r"\.\d+", "", raw)
            if pattern.search(raw):
                rep.add(c.line, "TNUM-2", message.format(cell=core(c.text)))
                break


def check_units(filled: list[Cell], name: str, rep: Report) -> None:
    """TNUM-3: no unit symbol on every cell."""
    if len(filled) < 3:
        return
    starts = [core(c.text).lstrip("(" + MINUS_CHARS + "+")[:1] for c in filled]
    ends = [re.sub(r"[)*\u2020\u2021]+$", "", core(c.text))[-1:] for c in filled]
    symbols = [
        s for s in sorted(set(starts)) if s in SIGN_UNITS and starts.count(s) >= 0.8 * len(filled)
    ]
    if ends.count("%") >= 0.8 * len(filled):
        symbols.append("%")
    for sym in symbols:
        rep.add(
            filled[0].line,
            "TNUM-3",
            f"'{sym}' on every cell of column '{name}'; state the unit once in the heading",
        )


def check_blanks(cells: list[Cell], name: str, rep: Report) -> None:
    """TNUM-4: no blank cell or bare dash in a numeric column."""
    for c in cells:
        txt = core(c.text)
        if txt == "" or txt in DASHES:
            kind = "blank" if not txt else "bare dash"
            rep.add(
                c.line,
                "TNUM-4",
                f"{kind} cell in column '{name}'; "
                "use a defined symbol or word (NA, n/a, <0.001) and explain it in a note",
            )
            return


def check_numeric_column(t: Table, cells: list[Cell], rules: Rules, rep: Report) -> None:
    name = header_name(t, cells[0].col)
    filled = [c for c in cells if is_numeric(c.text)]
    check_alignment(t, cells, name, rules, rep)
    check_decimals(filled, name, rep)
    check_number_format(filled, rep)
    check_units(filled, name, rep)
    check_blanks(cells, name, rep)


def check_spacers(t: Table, rep: Report) -> None:
    """TACC-1: no blank spacer rows or columns."""
    for row in t.body_rows():
        if len(row) > 1 and all(not core(c.text) for c in row):
            rep.add(row[0].line, "TACC-1", "blank spacer row; use spacing in CSS or group labels")
            break
    if t.ncols() <= 1 or len(t.rows) <= 1:
        return
    for j in range(t.ncols()):
        col_cells = [c for r in t.rows for c in r if c.col == j]
        if col_cells and all(not core(c.text) for c in col_cells):
            rep.add(t.line, "TACC-1", f"column {j + 1} is empty; remove spacer columns")
            break


def check_html_structure(t: Table, rep: Report) -> None:
    """TACC-1 header cells with scope, TSTR-6 no merged body cells."""
    header_cells = [c for r in t.rows for c in r if c.tag == "th"]
    if not header_cells:
        rep.add(t.line, "TACC-1", "table has no header cells (<th>)")
    else:
        noscope = [
            c
            for c in header_cells
            if c.attrs.get("scope", "") not in ("col", "row", "colgroup", "rowgroup")
            and "colspan" not in c.attrs
        ]
        if noscope:
            rep.add(
                noscope[0].line,
                "TACC-1",
                f'{len(noscope)} header cell(s) lack scope (scope="col" or "row")',
            )
    merged = [
        c
        for r in t.rows
        if r and r[0].section == "body"
        for c in r
        if c.tag == "td"
        and (
            c.attrs.get("colspan", "1") not in ("", "1")
            or c.attrs.get("rowspan", "1") not in ("", "1")
        )
    ]
    if merged:
        rep.add(
            merged[0].line,
            "TSTR-6",
            f"{len(merged)} merged body cell(s) (colspan or rowspan); "
            "split the table or keep cells single",
        )


def check_table(t: Table, rules: Rules, rep: Report) -> None:
    for cells in numeric_columns(t).values():
        check_numeric_column(t, cells, rules, rep)
    check_spacers(t, rep)
    if t.kind == "html":
        check_html_structure(t, rep)


def check_html_borders(p: HtmlTables, rules: Rules, rep: Report) -> None:
    """TCHR-1: no border on every cell, no vertical rules."""
    for attrs, t in zip(p.table_attrs, p.tables, strict=False):
        if attrs.get("border", "0") not in ("0", ""):
            rep.add(
                t.line, "TCHR-1", f'<table border="{attrs["border"]}"> draws a border on every cell'
            )
        if attrs.get("rules") in ("all", "cols") or attrs.get("frame") in (
            "box",
            "border",
            "vsides",
        ):
            rep.add(
                t.line, "TCHR-1", "table rules/frame attributes draw cell borders or vertical lines"
            )
    for sel, decl in rules:
        comps = [last_compound(s) for s in sel.split(",")]
        if not any(re.match(r"^(td|th)(\.[\w-]+)*$", c) for c in comps):
            continue
        if re.search(r"(^|;)\s*border\s*:\s*(?!none|0\b)[^;]+", decl) or re.search(
            r"(^|;)\s*border-(left|right)\s*:\s*(?!none|0\b)[^;]+", decl
        ):
            rep.add(
                1,
                "TCHR-1",
                f"CSS `{sel.strip()}` puts a border on every cell or draws vertical rules; "
                "use a rule under the header only",
            )
            break
    cells = [c for t in p.tables for r in t.rows for c in r if c.tag == "td"]
    styled = [
        c
        for c in cells
        if re.search(r"border(-left|-right)?\s*:\s*(?!none|0)", c.attrs.get("style", ""))
    ]
    if cells and len(styled) >= 0.5 * len(cells):
        rep.add(
            styled[0].line,
            "TCHR-1",
            "inline cell borders on most cells; use a rule under the header only",
        )


def check_tabular_figures(p: HtmlTables, text: str, rep: Report) -> None:
    """TLAY-5: numbers use tabular figures."""
    numeric = [t for t in p.tables if numeric_columns(t)]
    if numeric and not re.search(
        r"tabular-nums|tnum|font-variant-numeric|monospace|lining-nums", text
    ):
        rep.add(
            numeric[0].line,
            "TLAY-5",
            "numbers use proportional figures; "
            "set `font-variant-numeric: tabular-nums` on the table",
        )


def lint_text(path: str, text: str) -> list[Finding]:
    rep = Report(path)
    if Path(path).suffix.lower() in (".html", ".htm"):
        p = HtmlTables()
        p.feed(text)
        p.close()
        rules = css_rules(p.css)
        for t in p.tables:
            check_table(t, rules, rep)
        check_html_borders(p, rules, rep)
        check_tabular_figures(p, text, rep)
        images = p.images
    else:
        tables, images = parse_markdown(text)
        for t in tables:
            check_table(t, [], rep)
    for line, desc in images:
        if re.search(r"\btables?\b", desc, re.IGNORECASE):
            rep.add(
                line, "TACC-1", f"image of a table ({desc.strip()[:50]}); use real table markup"
            )
    return sorted(rep.findings, key=lambda f: (f.line, f.rule))


def main(argv: list[str]) -> int:
    args = [a for a in argv if a != "--json"]
    as_json = "--json" in argv
    if not args or any(a in ("-h", "--help") for a in args):
        print(__doc__)
        return 2
    findings: list[Finding] = []
    for a in args:
        p = Path(a)
        if not p.is_file():
            print(f"{a}: not a file", file=sys.stderr)
            return 2
        if p.suffix.lower() not in (".md", ".qmd", ".rmd", ".markdown", ".html", ".htm"):
            print(f"{a}: unsupported file type (Markdown and HTML only)", file=sys.stderr)
            return 2
        findings += lint_text(a, p.read_text(encoding="utf-8"))
    if as_json:
        print(json.dumps([asdict(f) for f in findings], indent=2))
    else:
        for f in findings:
            print(f"{f.path}:{f.line}: {f.rule} [{f.level}] {f.message}")
        if not findings:
            print("no findings (checks only the mechanical rules; read the table for the rest)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
