"""PDF -> raw spec rows, with layered fallbacks.

Strategy A: pdfplumber find_tables()/extract()     (primary)
Strategy B: pdfplumber word coordinates            (fallback 1, also a cross-check for A)
Strategy C: pypdf layout-mode text                 (fallback 2, also a reconciliation count)

A and B run on every page and are compared row by row. C always runs too, so
every page has three independent row counts in Run_Log.
"""
from __future__ import annotations

import hashlib
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

import pdfplumber
import pypdf

from .normalize import norm_key, norm_text, slug

log = logging.getLogger(__name__)

HEADER = ("spec type", "attribute", "value")
_FOOTER = re.compile(r"^page \d+$", re.IGNORECASE)


@dataclass
class RawRow:
    spec_type: str
    attribute: str
    value: str
    page: int
    method: str              # table | words | text
    confidence: str = "high"

    def key(self) -> tuple[str, str, str]:
        return (norm_key(self.spec_type), norm_key(self.attribute), norm_key(self.value))


@dataclass
class FileExtraction:
    file: str
    product_id: str
    sha256: str = ""
    pages: int = 0
    title: str = ""
    title_source: str = ""
    summary: str = ""
    summary_page: int | None = None
    rows: list[RawRow] = field(default_factory=list)
    strategy_per_page: list[str] = field(default_factory=list)
    rows_by_strategy: dict[str, int] = field(default_factory=lambda: {"A": 0, "B": 0, "C": 0})
    flags: list[dict] = field(default_factory=list)
    status: str = "OK"

    def flag(self, severity: str, check: str, detail: str, page: int | None = None):
        self.flags.append({"severity": severity, "product_id": self.product_id, "check": check,
                           "detail": detail, "source_file": self.file, "source_page": page})


def product_id_from_filename(name: str) -> str:
    stem = re.sub(r"(_datasheet)?\.pdf$", "", name, flags=re.IGNORECASE)
    return slug(stem)


def file_prefix(name: str) -> str:
    return re.sub(r"(_datasheet)?\.pdf$", "", name, flags=re.IGNORECASE)


# --------------------------------------------------------------------------- #
# Strategy A: ruled table
# --------------------------------------------------------------------------- #
def rows_from_table_cells(tables: list[list[list]], page_no: int, prev_ncols: int | None = None) -> list[RawRow] | None:
    """Find the table whose header row reads 'Spec type | Attribute | Value'
    (matched by text, any position, any column order). Repeated headers are
    dropped. If no header is found but a previous page had the spec table and
    this table has the same column count, it is read as a continuation."""
    for cells in tables:
        rows = [[norm_text(c) for c in r] for r in cells if r]
        col_idx = None
        start = 0
        for i, r in enumerate(rows):
            keys = [norm_key(c) for c in r]
            if all(h in keys for h in HEADER):
                col_idx = [keys.index(h) for h in HEADER]
                start = i + 1
                break
        if col_idx is None and prev_ncols and rows and len(rows[0]) == prev_ncols == 3:
            col_idx, start = [0, 1, 2], 0
        if col_idx is None:
            continue
        out = []
        for r in rows[start:]:
            vals = [r[j] if j < len(r) else "" for j in col_idx]
            if tuple(norm_key(v) for v in vals) == HEADER:
                continue          # repeated header
            if not any(vals):
                continue
            out.append(RawRow(*vals, page=page_no, method="table"))
        return out
    return None


def strategy_a(page, page_no: int, prev_ncols: int | None) -> list[RawRow] | None:
    tables = [t.extract() for t in page.find_tables()]
    return rows_from_table_cells(tables, page_no, prev_ncols)


# --------------------------------------------------------------------------- #
# Strategy B: word coordinates
# --------------------------------------------------------------------------- #
def _group_lines(words: list[dict], tol: float = 3.0) -> list[list[dict]]:
    lines: list[list[dict]] = []
    for w in sorted(words, key=lambda w: (round(w["top"], 1), w["x0"])):
        if lines and abs(lines[-1][0]["top"] - w["top"]) <= tol:
            lines[-1].append(w)
        else:
            lines.append([w])
    return [sorted(l, key=lambda w: w["x0"]) for l in lines]


def rows_from_words(words: list[dict], page_no: int, prev_bounds: tuple | None = None
                    ) -> tuple[list[RawRow] | None, tuple | None]:
    """Rebuild rows from positioned words. Returns (rows, (attr_x0, value_x0, size)).

    Column boundaries come from the x0 of the header words 'Spec', 'Attribute',
    'Value'. Only words at the table's font size are used, which drops the
    title, summary and 'Page N' footer. A line with an empty Spec-type column
    continues the previous row."""
    lines = _group_lines(words)
    bounds = None
    hdr_i = None
    for i, l in enumerate(lines):
        txt = norm_key(" ".join(w["text"] for w in l))
        if txt.startswith("spec type") and "attribute" in txt and "value" in txt:
            xa = next(w["x0"] for w in l if norm_key(w["text"]) == "attribute")
            xv = next(w["x0"] for w in l if norm_key(w["text"]) == "value")
            bounds = (xa, xv, l[0].get("size"))
            hdr_i = i
            break
    if bounds is None:
        if prev_bounds is None:
            return None, None
        bounds, hdr_i = prev_bounds, -1
    xa, xv, size = bounds
    out: list[RawRow] = []
    for l in lines[hdr_i + 1:]:
        if size is not None:
            l = [w for w in l if abs(w.get("size", size) - size) < 0.6]
        if not l:
            continue
        txt = norm_text(" ".join(w["text"] for w in l))
        if _FOOTER.match(txt):
            continue
        if norm_key(txt).startswith("spec type attribute value"):
            continue      # repeated header
        cols = ["", "", ""]
        for w in l:
            c = 0 if w["x0"] < xa - 1 else (1 if w["x0"] < xv - 1 else 2)
            cols[c] = (cols[c] + " " + w["text"]).strip()
        if cols[0]:
            out.append(RawRow(cols[0], cols[1], cols[2], page=page_no, method="words"))
        elif out:
            prev = out[-1]
            prev.attribute = norm_text(prev.attribute + " " + cols[1])
            prev.value = norm_text(prev.value + " " + cols[2])
        else:
            # Continuation with no row to attach to: keep it as its own row.
            out.append(RawRow("", cols[1], cols[2], page=page_no, method="words"))
    return out, bounds


def strategy_b(page, page_no: int, prev_bounds):
    words = page.extract_words(extra_attrs=["size"])
    return rows_from_words(words, page_no, prev_bounds)


# --------------------------------------------------------------------------- #
# Strategy C: pypdf layout text
# --------------------------------------------------------------------------- #
_FIELDS = re.compile(r"\S+(?: \S+)*")      # runs separated by 2+ spaces
_HDR_TEXT = re.compile(r"Spec\s+type\s+Attribute\s+Value", re.IGNORECASE)


def rows_from_layout_text(text: str, page_no: int, prev_offsets: tuple | None = None
                          ) -> tuple[list[RawRow] | None, tuple | None]:
    """Split each line on 2+ spaces. Each field is assigned to a column by its
    character offset vs the header's offsets. Lines without a Spec-type field
    continue the previous row."""
    lines = text.splitlines()
    offsets = None
    start = 0
    for i, line in enumerate(lines):
        m = _HDR_TEXT.search(line)
        if m:
            offsets = (m.start(), line.index("Attribute", m.start()), line.index("Value", m.start()))
            start = i + 1
            break
    if offsets is None:
        if prev_offsets is None:
            return None, None
        offsets = prev_offsets
    oa, ov = offsets[1], offsets[2]
    out: list[RawRow] = []
    for line in lines[start:]:
        if not line.strip():
            continue
        if _FOOTER.match(line.strip()) or _HDR_TEXT.search(line):
            continue
        cols = ["", "", ""]
        for m in _FIELDS.finditer(line):
            pos = m.start()
            c = 0 if pos < oa - 2 else (1 if pos < ov - 2 else 2)
            cols[c] = (cols[c] + " " + m.group()).strip()
        if cols[0]:
            out.append(RawRow(cols[0], cols[1], cols[2], page=page_no, method="text", confidence="low"))
        elif out:
            prev = out[-1]
            prev.attribute = norm_text(prev.attribute + " " + cols[1])
            prev.value = norm_text(prev.value + " " + cols[2])
    return out, offsets


# --------------------------------------------------------------------------- #
# Title + summary
# --------------------------------------------------------------------------- #
def title_and_summary(page) -> tuple[str, str, str]:
    """Return (title, summary, method). Title = largest bold text on page 1.
    Summary = regular text (the most common non-table size) above the
    'Specifications' heading."""
    lines = page.extract_text_lines(return_chars=True, strip=True)
    info = []
    for l in lines:
        ch = [c for c in l["chars"] if c["text"].strip()]
        if not ch:
            continue
        size = max(round(c["size"], 1) for c in ch)
        bold = all("bold" in c["fontname"].lower() for c in ch)
        info.append((norm_text(l["text"]), size, bold, l["top"]))
    spec_top = next((t for txt, _, _, t in info if norm_key(txt) == "specifications"), None)
    above = [x for x in info if spec_top is None or x[3] < spec_top]
    bolds = [x for x in above if x[2]]
    if bolds:
        tsize = max(x[1] for x in bolds)
        title = norm_text(" ".join(x[0] for x in bolds if x[1] == tsize))
        title_bottom = max(x[3] for x in bolds if x[1] == tsize)
        body = [x for x in above if not x[2] and x[3] > title_bottom]
        if body:
            sizes = [x[1] for x in body]
            common = max(set(sizes), key=sizes.count)
            summary = norm_text(" ".join(x[0] for x in body if x[1] == common))
        else:
            summary = ""
        if title and spec_top is not None:
            return title, summary, "font"
    # Fallback: first line = title; lines until 'Specifications' = summary.
    txt = [norm_text(x) for x in (page.extract_text() or "").splitlines() if norm_text(x)]
    if not txt:
        return "", "", "none"
    title = txt[0]
    summ = []
    for t in txt[1:]:
        if norm_key(t) == "specifications":
            break
        summ.append(t)
    return title, norm_text(" ".join(summ)), "first-line"


# --------------------------------------------------------------------------- #
# Per-file driver
# --------------------------------------------------------------------------- #
def _compare(a: list[RawRow], b: list[RawRow], fx: FileExtraction, page_no: int) -> None:
    """Mark A rows high if B agrees row-for-row, else medium + diff flag."""
    n = max(len(a), len(b))
    if len(a) != len(b):
        fx.flag("warn", "strategy_disagreement",
                f"Row count differs on page {page_no}: table={len(a)} words={len(b)}", page_no)
    for i in range(n):
        ra = a[i] if i < len(a) else None
        rb = b[i] if i < len(b) else None
        if ra and rb and ra.key() == rb.key():
            ra.confidence = "high"
            continue
        if ra:
            ra.confidence = "medium"
        fx.flag("warn", "strategy_disagreement",
                f"Row {i + 1} on page {page_no}: table={ra and (ra.spec_type, ra.attribute, ra.value)} "
                f"words={rb and (rb.spec_type, rb.attribute, rb.value)}", page_no)


def extract_file(path: Path) -> FileExtraction:
    fx = FileExtraction(file=path.name, product_id=product_id_from_filename(path.name))
    fx.sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
    try:
        reader = pypdf.PdfReader(str(path))
    except Exception as e:                       # noqa: BLE001
        reader = None
        log.warning("%s: pypdf could not open (%s)", path.name, e)
    try:
        pdf = pdfplumber.open(str(path))
    except Exception as e:                       # noqa: BLE001
        pdf = None
        log.warning("%s: pdfplumber could not open (%s)", path.name, e)
        fx.flag("warn", "open_failed", f"pdfplumber could not open file: {e}")

    n_pages = len(pdf.pages) if pdf else (len(reader.pages) if reader else 0)
    fx.pages = n_pages
    prev_ncols = prev_bounds = prev_offsets = None
    try:
        for i in range(n_pages):
            page_no = i + 1
            page = pdf.pages[i] if pdf else None
            if page is not None and not page.chars:
                fx.flag("error", "NEEDS_OCR", "Page has no text layer; skipped (OCR not implemented)", page_no)
                fx.strategy_per_page.append(f"p{page_no}:NEEDS_OCR")
                fx.status = "NEEDS_OCR"
                continue

            if page_no == 1 and page is not None:
                try:
                    fx.title, fx.summary, how = title_and_summary(page)
                    fx.title_source = how
                    fx.summary_page = 1 if fx.summary else None
                    if how != "font":
                        fx.flag("warn", "title_fallback", f"Title/summary found by '{how}' fallback", 1)
                except Exception as e:           # noqa: BLE001
                    fx.flag("warn", "title_failed", f"Title extraction failed: {e}", 1)

            a = b = c = None
            if page is not None:
                try:
                    a = strategy_a(page, page_no, prev_ncols)
                except Exception as e:           # noqa: BLE001
                    fx.flag("warn", "strategy_a_error", f"{type(e).__name__}: {e}", page_no)
                try:
                    b, bnd = strategy_b(page, page_no, prev_bounds)
                    prev_bounds = bnd or prev_bounds
                except Exception as e:           # noqa: BLE001
                    fx.flag("warn", "strategy_b_error", f"{type(e).__name__}: {e}", page_no)
            if reader is not None:
                try:
                    text = reader.pages[i].extract_text(extraction_mode="layout")
                    c, off = rows_from_layout_text(text, page_no, prev_offsets)
                    prev_offsets = off or prev_offsets
                except Exception as e:           # noqa: BLE001
                    fx.flag("warn", "strategy_c_error", f"{type(e).__name__}: {e}", page_no)

            for k, v in (("A", a), ("B", b), ("C", c)):
                fx.rows_by_strategy[k] += len(v or [])

            if a:
                prev_ncols = 3
                if b is not None:
                    _compare(a, b, fx, page_no)
                    used = "A+B" if all(r.confidence == "high" for r in a) else "A(B disagrees)"
                else:
                    for r in a:
                        r.confidence = "medium"
                    used = "A"
                rows = a
            elif b:
                for r in b:
                    r.confidence = "medium"
                fx.flag("warn", "fallback_used", "Strategy A found no spec table; used word coordinates (B)", page_no)
                rows, used = b, "B"
            elif c:
                fx.flag("warn", "fallback_used", "Strategies A and B failed; used pypdf layout text (C)", page_no)
                rows, used = c, "C"
            else:
                rows, used = [], "none"
                if a is None and b is None and c is None:
                    fx.flag("info", "no_table_on_page", "No spec table found on this page by any strategy", page_no)

            if c is not None and rows and [r.key() for r in c] != [r.key() for r in rows]:
                fx.flag("info", "strategy_c_disagreement",
                        f"pypdf layout text gives {len(c)} rows vs {len(rows)} used", page_no)
            fx.rows.extend(rows)
            fx.strategy_per_page.append(f"p{page_no}:{used}")
    finally:
        if pdf is not None:
            pdf.close()

    if not fx.rows:
        fx.status = "FAILED"
        fx.flag("error", "file_failed", "No spec rows extracted by any strategy")
    if not fx.title:
        fx.flag("warn", "title_missing", "No title found; product_name falls back to file name", 1)
    return fx
