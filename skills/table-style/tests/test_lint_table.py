"""Tests for lint_table.py. Run: uv run --with pytest pytest skills/table-style/tests"""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "lint_table.py"
spec = importlib.util.spec_from_file_location("lint_table", SCRIPT)
assert spec is not None
assert spec.loader is not None
lt = importlib.util.module_from_spec(spec)
sys.modules["lint_table"] = lt
spec.loader.exec_module(lt)

FS = "\u2007"  # figure space
PS = "\u2008"  # punctuation space


def rules(text, name="t.md"):
    return sorted({f.rule for f in lt.lint_text(name, text)})


GOOD_MD = """\
| Service | p50 (ms) | Share (%) |
|:--|--:|--:|
| Search | 38.5 | 12.0 |
| Recs | 120.0 | 8.5 |
| Auth | 9.0 | 4.1 |
"""


def test_good_markdown_passes():
    assert rules(GOOD_MD) == []


def test_centred_numbers_flagged_tlay1():
    assert "TLAY-1" in rules(GOOD_MD.replace("--:", ":-:"))


def test_default_alignment_flagged():
    assert "TLAY-1" in rules(GOOD_MD.replace("--:", "---"))


def test_ragged_decimals_flagged_tlay2():
    md = "| A | B |\n|:--|--:|\n| x | 38 |\n| y | 41.5 |\n| z | 120 |\n"
    assert "TLAY-2" in rules(md)


def test_ascii_space_padding_not_enough():
    md = "| A | B |\n|:--|--:|\n| x | 38   |\n| y | 41.5 |\n| z | 120  |\n"
    msgs = [f.message for f in lt.lint_text("t.md", md) if f.rule == "TLAY-2"]
    assert msgs
    assert "ASCII" in msgs[0]


def test_figure_space_padding_passes():
    md = f"| A | B |\n|:--|--:|\n| x | 38{PS}{FS} |\n| y | 41.5 |\n| z | 120{PS}{FS} |\n"
    assert "TLAY-2" not in rules(md)


def test_hanging_parenthesis_and_stars_ignored_in_alignment():
    md = "| T | Est |\n|:--|--:|\n| a | 0.83* |\n| b | (0.12) |\n| c | 0.41** |\n"
    assert "TLAY-2" not in rules(md)


def test_blank_and_dash_flagged_tnum4():
    md = "| A | B |\n|:--|--:|\n| x | 1.5 |\n| y |  |\n| z | 2.5 |\n"
    assert "TNUM-4" in rules(md)
    assert "TNUM-4" in rules(md.replace("|  |", "| - |"))


def test_hyphen_minus_and_leading_zero_tnum2():
    md = "| A | B |\n|:--|--:|\n| x | -0.6 |\n| y | .5 |\n| z | 2.5 |\n"
    msgs = [f.message for f in lt.lint_text("t.md", md) if f.rule == "TNUM-2"]
    assert any("true minus" in m for m in msgs)
    assert any("leading zero" in m for m in msgs)


def test_true_minus_ok():
    md = "| A | B |\n|:--|--:|\n| x | \u22120.6 |\n| y | 0.5 |\n| z | 2.5 |\n"
    assert "TNUM-2" not in rules(md)


def test_thousands_separator_tnum2():
    md = "| A | N |\n|:--|--:|\n| x | 48210 |\n| y | 12004 |\n| z | 99999 |\n"
    assert "TNUM-2" in rules(md)
    assert "TNUM-2" not in rules(
        md.replace("48210", "48,210").replace("12004", "12,004").replace("99999", "99,999")
    )


def test_unit_on_every_cell_tnum3():
    md = "| A | Rev |\n|:--|--:|\n| x | $4.1 |\n| y | $4.5 |\n| z | $3.9 |\n"
    assert "TNUM-3" in rules(md)


def test_code_fence_ignored():
    assert rules("```\n" + GOOD_MD.replace("--:", ":-:") + "```\n") == []


def test_image_of_table_tacc1():
    assert "TACC-1" in rules("![Table 2 results](table2.png)\n")
    assert "TACC-1" not in rules("![A cat](cat.png)\n")


def test_text_columns_not_flagged():
    md = "| A | B |\n|:--|:--|\n| x | red |\n| y | blue |\n"
    assert rules(md) == []


GOOD_HTML = """<style>
table { font-variant-numeric: tabular-nums; }
td.num, th.num { text-align: right; }
thead th { border-bottom: 1px solid #000; }
</style>
<table>
<thead><tr><th scope="col">Arm</th><th scope="col" class="num">Users</th></tr></thead>
<tbody>
<tr><th scope="row">Control</th><td class="num">48,210</td></tr>
<tr><th scope="row">B</th><td class="num">12,004</td></tr>
<tr><th scope="row">C</th><td class="num">47,980</td></tr>
</tbody></table>
"""


def test_good_html_passes():
    assert rules(GOOD_HTML, "t.html") == []


def test_html_left_aligned_numbers():
    assert "TLAY-1" in rules(
        GOOD_HTML.replace("td.num, th.num { text-align: right; }", ""), "t.html"
    )


def test_html_inline_right_alignment():
    h = GOOD_HTML.replace("td.num, th.num { text-align: right; }", "").replace(
        'class="num"', 'style="text-align:right"'
    )
    assert "TLAY-1" not in rules(h, "t.html")


def test_html_unknown_selector_not_flagged():
    h = GOOD_HTML.replace(
        "td.num, th.num { text-align: right; }", "td:nth-child(2) { text-align: right; }"
    )
    assert "TLAY-1" not in rules(h, "t.html")


def test_html_missing_scope_and_th():
    assert "TACC-1" in rules(
        GOOD_HTML.replace(' scope="col"', "").replace(' scope="row"', ""), "t.html"
    )
    no_th = GOOD_HTML.replace("<th", "<td").replace("</th>", "</td>")
    assert "TACC-1" in rules(no_th, "t.html")


def test_html_borders_tchr1():
    assert "TCHR-1" in rules(
        GOOD_HTML.replace(
            "thead th { border-bottom: 1px solid #000; }", "td, th { border: 1px solid #000; }"
        ),
        "t.html",
    )
    assert "TCHR-1" in rules(GOOD_HTML.replace("<table>", '<table border="1">'), "t.html")
    assert "TCHR-1" in rules(
        GOOD_HTML.replace(
            "thead th { border-bottom: 1px solid #000; }", "td { border-left: 1px solid #000; }"
        ),
        "t.html",
    )


def test_html_merged_body_cells_tstr6():
    h = GOOD_HTML.replace(
        '<tr><th scope="row">B</th><td class="num">12,004</td></tr>',
        '<tr><td colspan="2">Group</td></tr>',
    )
    assert "TSTR-6" in rules(h, "t.html")


def test_html_header_colspan_allowed():
    h = GOOD_HTML.replace(
        "<thead><tr>", '<thead><tr><th colspan="2" scope="colgroup">Both</th></tr><tr>'
    )
    assert "TSTR-6" not in rules(h, "t.html")


def test_html_tabular_figures_tlay5():
    assert "TLAY-5" in rules(
        GOOD_HTML.replace("table { font-variant-numeric: tabular-nums; }", ""), "t.html"
    )


def test_html_spacer_row_tacc1():
    h = GOOD_HTML.replace("</tbody>", "<tr><td></td><td></td></tr></tbody>")
    assert "TACC-1" in rules(h, "t.html")


def test_cli_exit_codes_and_json(tmp_path):
    good = tmp_path / "good.md"
    good.write_text(GOOD_MD)
    bad = tmp_path / "bad.md"
    bad.write_text(GOOD_MD.replace("--:", ":-:"))

    def run(*a):
        # The interpreter, script path and arguments are this test's own fixtures
        return subprocess.run(  # noqa: S603
            [sys.executable, str(SCRIPT), *a], capture_output=True, text=True, check=False
        )

    assert run(str(good)).returncode == 0
    r = run("--json", str(bad))
    assert r.returncode == 1
    assert json.loads(r.stdout)[0]["rule"] == "TLAY-1"
    assert run(str(tmp_path / "missing.md")).returncode == 2
    other = tmp_path / "x.csv"
    other.write_text("a,b")
    assert run(str(other)).returncode == 2


def test_great_tables_decimal_alignment_is_aligned():
    # Exact cell text from great_tables cols_align_decimal(): figure spaces, and for a whole number
    # one ordinary space where the decimal point would be.
    cells = [
        "\u2007\u20072.04\u2007",
        "\u2007\u20070.8\u2007\u2007",
        "\u200712.35\u2007",
        "151 \u2007\u2007\u2007",
        "\u2007\u20070.041",
    ]
    rows = "".join(
        f"<tr><th scope='row'>r{i}</th><td style='text-align:right'>{c}</td></tr>"
        for i, c in enumerate(cells)
    )
    h = (
        "<style>table{font-variant-numeric:tabular-nums}</style><table><thead><tr>"
        "<th scope='col'>m</th><th scope='col'>est</th></tr></thead><tbody>"
        + rows
        + "</tbody></table>"
    )
    assert "TLAY-2" not in rules(h, "t.html")


def test_ascii_only_trailing_space_still_ragged_in_html():
    h = (
        "<style>table{font-variant-numeric:tabular-nums}</style><table><thead><tr>"
        "<th scope='col'>m</th><th scope='col'>est</th></tr></thead><tbody>"
        "<tr><th scope='row'>a</th><td style='text-align:right'>38   </td></tr>"
        "<tr><th scope='row'>b</th><td style='text-align:right'>41.5</td></tr>"
        "</tbody></table>"
    )
    assert "TLAY-2" in rules(h, "t.html")


def test_merged_cell_in_footer_is_allowed():
    h = GOOD_HTML.replace(
        "</tbody>", '</tbody><tfoot><tr><td colspan="2">Source: x</td></tr></tfoot>'
    )
    assert "TSTR-6" not in rules(h, "t.html")
