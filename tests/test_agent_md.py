"""catalog_for_agent.md: complete, traceable and deterministic."""
from __future__ import annotations

import csv
import re

import pytest

from src.agent_md import COMPAT_HEADER, QA_HEADER, SPEC_HEADER, _cell, render_markdown
from src.catalog import build_catalog
from src.extract import FileExtraction, RawRow


@pytest.fixture(scope="session")
def md(csv_dir) -> str:
    return (csv_dir / "catalog_for_agent.md").read_text(encoding="utf-8")


def _csv(csv_dir, name):
    with (csv_dir / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _table_after(lines, header, start=0):
    i = lines.index(header, start)
    rows = []
    for line in lines[i + 2:]:
        if not line.startswith("| "):
            break
        rows.append(line)
    return rows


def _sections(md):
    """product name -> section text"""
    parts = re.split(r"^### ", md.split("## Compatibility")[0], flags=re.M)[1:]
    return {p.split("\n", 1)[0]: p for p in parts}


def test_one_section_per_product(md, products):
    secs = _sections(md)
    assert sorted(secs) == sorted(p["product_name"] for p in products.values())
    assert len(secs) == 20


def test_every_spec_row_present(md, csv_dir):
    lines = md.split("\n")
    spec_rows = []
    start = 0
    while True:
        try:
            i = lines.index(SPEC_HEADER, start)
        except ValueError:
            break
        rows = _table_after(lines, SPEC_HEADER, start)
        spec_rows += rows
        start = i + 1
    long = _csv(csv_dir, "Specs_Long.csv")
    assert len(spec_rows) == len(long) == 486
    assert sum(r.endswith("(summary)") or "(summary) |" in r for r in spec_rows) == 20


def test_product_header_fields(md):
    sec = _sections(md)["AIB-MN33-S1"]
    assert "- Category: Partner System" in sec
    assert "- Lifecycle: Active" in sec
    assert "- Summary: Aetina Mini Series" in sec
    assert ("| Max AI Performance, Super mode (TOPS) | 117 TOPS | super | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |"
            in sec)
    nano = _sections(md)["Jetson Nano"]
    assert "- Lifecycle: not stated" in nano
    assert "Max AI Performance (TOPS)" not in nano        # not stated -> absent, never 0


def test_summary_values_marked(md):
    sec = _sections(md)["Jetson Orin Nano Super Developer Kit"]
    assert "| price_usd (summary) | 249 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |" in sec


def test_compatibility_with_match_note(md, csv_dir):
    rows = _table_after(md.split("\n"), COMPAT_HEADER)
    assert len(rows) == len(_csv(csv_dir, "Compatibility.csv"))
    assert any("AIB-MN33-S1 | module | Jetson Orin NX 8GB" in r and
               "no datasheet in catalog; the 16GB variant is a different SKU" in r for r in rows)
    assert any("EAC-2100 | module_family" in r and "Family match only" in r for r in rows)


def test_qa_flags_warn_and_info(md, csv_dir):
    rows = _table_after(md.split("\n"), QA_HEADER)
    flags = [f for f in _csv(csv_dir, "QA_Flags.csv") if f["severity"] in ("warn", "info")]
    assert len(rows) == len(flags)
    assert {r.split(" | ")[0][2:] for r in rows} <= {"warn", "info"}
    assert any("shock_equals_vibration" in r for r in rows)


def test_no_timestamp(md):
    assert not re.search(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", md)


def test_deterministic_and_escaped():
    fx = FileExtraction(file="Vendor_Box_datasheet.pdf", product_id="vendor-box", title="Box", title_source="font")
    fx.rows = [RawRow("Identity", "Manufacturer", "Vendor", 1, "table"),
               RawRow("I/O", "Ports", "A | B", 1, "table")]
    a = render_markdown(build_catalog([fx]), [])
    b = render_markdown(build_catalog([fx]), [])
    assert a == b
    assert "| Ports | A \\| B | base | Vendor_Box_datasheet.pdf | 1 |" in a
    assert _cell(None) == "" and _cell(True) == "TRUE"
