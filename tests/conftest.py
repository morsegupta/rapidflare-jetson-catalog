"""Shared fixtures.

If the datasheet PDFs are present in data/raw/, the catalog is rebuilt from
them for the test session. Otherwise (e.g. a fresh clone, where PDFs are not
committed) the committed output/jetson_catalog.xlsx is tested instead.
"""
from __future__ import annotations

from pathlib import Path

import openpyxl
import pytest

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
COMMITTED = ROOT / "output" / "jetson_catalog.xlsx"


def have_pdfs() -> bool:
    return RAW.is_dir() and any(RAW.glob("*.pdf"))


@pytest.fixture(scope="session")
def catalog_path(tmp_path_factory) -> Path:
    if have_pdfs():
        from src.pipeline import run
        out = tmp_path_factory.mktemp("catalog") / "jetson_catalog.xlsx"
        run(RAW, out)
        return out
    if COMMITTED.exists():
        return COMMITTED
    pytest.skip("No PDFs in data/raw and no committed catalog")


def _sheet(wb, name):
    rows = list(wb[name].iter_rows(values_only=True))
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:]]


@pytest.fixture(scope="session")
def csv_dir(catalog_path) -> Path:
    """The agent CSVs written next to whichever catalog is under test."""
    return catalog_path.parent / "agent_knowledge"


@pytest.fixture(scope="session")
def wb(catalog_path):
    w = openpyxl.load_workbook(catalog_path)
    return {name: _sheet(w, name) for name in w.sheetnames if name != "README"} | {"_names": w.sheetnames}


@pytest.fixture(scope="session")
def products(wb):
    return {p["product_id"]: p for p in wb["Products"]}


@pytest.fixture(scope="session")
def sources(wb):
    return {p["product_id"]: p for p in wb["Products_Sources"]}
