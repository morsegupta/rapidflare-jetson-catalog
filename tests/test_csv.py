"""The agent CSVs in agent_knowledge/ must mirror the workbook exactly."""
from __future__ import annotations

import csv

import openpyxl
import pytest

SHEETS = ["Products", "Products_Sources", "Specs_Long", "Compatibility", "QA_Flags"]


def _read_csv(path):
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), "no BOM"
    text = raw.decode("utf-8")              # must be valid UTF-8
    rows = list(csv.reader(text.splitlines()))
    return rows[0], rows[1:]


def _as_csv_text(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    return str(v)


def test_all_csvs_present(csv_dir):
    names = sorted(p.name for p in csv_dir.glob("*.csv"))
    assert names == sorted([f"{s}.csv" for s in SHEETS] + ["Column_Dictionary.csv"])


@pytest.mark.parametrize("sheet", SHEETS)
def test_csv_matches_sheet(catalog_path, csv_dir, sheet):
    ws = openpyxl.load_workbook(catalog_path)[sheet]
    xl = list(ws.iter_rows(values_only=True))
    hdr, rows = _read_csv(csv_dir / f"{sheet}.csv")
    assert hdr == list(xl[0])
    assert len(rows) == len(xl) - 1
    for r_csv, r_xl in zip(rows, xl[1:]):
        assert r_csv == [_as_csv_text(v) for v in r_xl]


def test_unicode_survives(csv_dir):
    _, rows = _read_csv(csv_dir / "Products.csv")
    text = "\n".join(",".join(r) for r in rows)
    assert "115 × 41 × 227.2 mm" in text and "°C" in text


def test_column_dictionary(catalog_path, csv_dir, wb):
    hdr, rows = _read_csv(csv_dir / "Column_Dictionary.csv")
    assert hdr == ["column", "unit", "type", "description", "products_with_value"]
    assert [r[0] for r in rows] == list(wb["Products"][0].keys())
    # identical to the dictionary block in the README sheet
    ws = openpyxl.load_workbook(catalog_path)["README"]
    vals = list(ws.iter_rows(values_only=True))
    start = next(i for i, r in enumerate(vals) if list(r[:5]) == hdr)
    readme = [[_as_csv_text(v) for v in r[:5]] for r in vals[start + 1:]]
    assert rows == readme
    by_col = {r[0]: r for r in rows}
    assert by_col["ai_perf_tops"][1] == "TOPS" and by_col["ai_perf_tops"][4] == "15"   # 15 table rows
