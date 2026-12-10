"""Strategies A (table), B (words) and C (pypdf text) must agree on all 20 files.
Needs the PDFs in data/raw/ (not committed); skipped otherwise."""
from __future__ import annotations

import zipfile

import pdfplumber
import pypdf
import pytest

from src.extract import extract_file, file_prefix, rows_from_layout_text, strategy_a, strategy_b
from src.pipeline import collect_pdfs
from src.schema import KNOWN_ROW_COUNTS

from .conftest import RAW, have_pdfs

pytestmark = pytest.mark.skipif(not have_pdfs(), reason="datasheet PDFs not in data/raw")

PDFS = sorted(RAW.glob("*.pdf")) if have_pdfs() else []


@pytest.mark.parametrize("pdf", PDFS, ids=lambda p: p.name)
def test_strategies_agree(pdf):
    a_all, b_all, c_all = [], [], []
    reader = pypdf.PdfReader(str(pdf))
    with pdfplumber.open(str(pdf)) as doc:
        ncols = bounds = offs = None
        for i, page in enumerate(doc.pages):
            a = strategy_a(page, i + 1, ncols) or []
            ncols = 3 if a else ncols
            b, bnd = strategy_b(page, i + 1, bounds)
            bounds = bnd or bounds
            c, off = rows_from_layout_text(reader.pages[i].extract_text(extraction_mode="layout"), i + 1, offs)
            offs = off or offs
            a_all += a
            b_all += b or []
            c_all += c or []
    ka, kb, kc = ([(r.key(), r.page) for r in x] for x in (a_all, b_all, c_all))
    assert ka == kb, "table vs words disagree"
    assert ka == kc, "table vs pypdf text disagree"
    assert len(ka) == KNOWN_ROW_COUNTS[file_prefix(pdf.name)]


@pytest.mark.parametrize("pdf", PDFS, ids=lambda p: p.name)
def test_extract_file_high_confidence(pdf):
    fx = extract_file(pdf)
    assert fx.status == "OK"
    assert all(r.confidence == "high" for r in fx.rows)
    assert all("\n" not in r.attribute + r.value for r in fx.rows)
    assert not any(r.key() == ("spec type", "attribute", "value") for r in fx.rows), "repeated header leaked"
    assert fx.title and fx.summary


def test_split_table_keeps_real_page():
    fx = extract_file(RAW / "Aetina_AIB_MN33_S1_datasheet.pdf")
    pages = {r.attribute: r.page for r in fx.rows}
    assert pages["USB Ports"] == 1
    assert pages["Max AI Performance, Super mode (TOPS)"] == 2
    assert pages["Vibration Rating"] == 2


def test_zip_input(tmp_path):
    z = tmp_path / "fde-datasheets.zip"
    with zipfile.ZipFile(z, "w") as zf:
        for p in PDFS[:2]:
            zf.write(p, f"fde-datasheets/{p.name}")
        zf.writestr("__MACOSX/fde-datasheets/._x.pdf", b"junk")
        zf.writestr("fde-datasheets/.hidden.pdf", b"junk")
    out = tmp_path / "unz"
    out.mkdir()
    got = collect_pdfs(z, out)
    assert [p.name for p in got] == [p.name for p in PDFS[:2]]


def test_bad_file_does_not_crash_run(tmp_path):
    from src.pipeline import run
    d = tmp_path / "in"
    d.mkdir()
    (d / "Broken_datasheet.pdf").write_bytes(b"%PDF-1.4 not really a pdf")
    (d / PDFS[0].name).write_bytes(PDFS[0].read_bytes())
    extractions, flags, cat = run(d, tmp_path / "out.xlsx")
    status = {fx.file: fx.status for fx in extractions}
    assert status["Broken_datasheet.pdf"] == "FAILED"
    assert status[PDFS[0].name] == "OK"
    assert len(cat.products) == 1
    assert any(f["check"] == "file_failed" for f in flags)
