"""openpyxl workbook writer: all sheets, in order, with formatting."""
from __future__ import annotations

import csv
import datetime as _dt
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .catalog import SPECS_LONG_COLUMNS, Catalog
from .schema import PIPELINE_VERSION, column_info

HEADER_FONT = Font(bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")

QA_COLUMNS = ["severity", "product_id", "check", "detail", "source_file", "source_page"]
COMPAT_COLUMNS = ["product_id", "product_name", "category", "relation", "compatible_with",
                  "catalog_modules_in_same_family", "module_in_catalog", "match_note", "source"]
RUN_LOG_COLUMNS = ["file", "sha256", "pages", "rows_extracted", "expected_rows", "rows_by_strategy",
                   "strategy_used_per_page", "status", "warnings_count", "run_timestamp", "pipeline_version"]


DICT_COLUMNS = ["column", "unit", "type", "description", "products_with_value"]


def column_dictionary(cat: Catalog) -> list[dict]:
    """Rows of the column dictionary (README sheet and Column_Dictionary.csv)."""
    info = column_info()
    out = []
    for col in cat.columns:
        unit, typ, desc = info.get(col, ("", "text", "Unmapped datasheet attribute, raw text (see QA_Flags)"))
        n = sum(1 for p in cat.products if p.get(col) is not None and p.get(col) != "")
        out.append({"column": col, "unit": unit, "type": typ, "description": desc, "products_with_value": n})
    return out


def _csv_cell(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    return v


def write_agent_csvs(out_dir: Path, cat: Catalog, flags: list[dict]) -> list[Path]:
    """Write the agent-facing sheets as UTF-8 CSVs (comma-separated, header row,
    blank = not stated, booleans TRUE/FALSE). Same data as the workbook."""
    out_dir.mkdir(parents=True, exist_ok=True)
    tables = [
        ("Products.csv", cat.columns, cat.products),
        ("Products_Sources.csv", cat.columns, cat.sources),
        ("Specs_Long.csv", SPECS_LONG_COLUMNS, cat.specs_long),
        ("Compatibility.csv", COMPAT_COLUMNS, cat.compatibility),
        ("QA_Flags.csv", QA_COLUMNS, flags),
        ("Column_Dictionary.csv", DICT_COLUMNS, column_dictionary(cat)),
    ]
    written = []
    for name, columns, rows in tables:
        path = out_dir / name
        with path.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(columns)
            for r in rows:
                w.writerow([_csv_cell(r.get(c)) for c in columns])
        written.append(path)
    return written


def _write_table(ws,columns: list[str], rows: list[dict], freeze: str = "A2", max_width: int = 60):
    ws.append(columns)
    for c in ws[1]:
        c.font, c.fill = HEADER_FONT, HEADER_FILL
        c.alignment = Alignment(vertical="center")
    for r in rows:
        ws.append([r.get(c) for c in columns])
    ws.freeze_panes = freeze
    if rows:
        ws.auto_filter.ref = f"A1:{get_column_letter(len(columns))}{len(rows) + 1}"
    for i, col in enumerate(columns, 1):
        width = max([len(str(col))] + [len(str(r.get(col))) for r in rows if r.get(col) is not None])
        ws.column_dimensions[get_column_letter(i)].width = min(max(width + 2, 8), max_width)


def _non_empty_cols(columns, rows):
    return [c for c in columns if any(r.get(c) is not None and r.get(c) != "" for r in rows)]


def write_workbook(path: Path, cat: Catalog, flags: list[dict], run_log: list[dict], timestamp: str) -> None:
    wb = Workbook()
    # Fixed document properties so re-runs only differ in the Run_Log timestamp.
    fixed = _dt.datetime(2000, 1, 1)
    wb.properties.created = fixed
    wb.properties.modified = fixed
    wb.properties.creator = "rapidflare-jetson-catalog pipeline"

    # 1. README
    ws = wb.active
    ws.title = "README"
    intro = [
        ["NVIDIA Jetson / IGX product catalog, built from 20 datasheet PDFs by a deterministic pipeline (no LLM)."],
        [f"Pipeline version {PIPELINE_VERSION}. Run details: see Run_Log."],
        [""],
        ["How to read this workbook"],
        ["Products: one row per datasheet, normalised columns. A BLANK cell means 'not stated in the datasheet' "
         "(never 0, never FALSE). 0 and FALSE are only written when the datasheet says so."],
        ["Products_Sources: same rows and columns as Products. Each cell gives the source of the value in the same "
         "position: '<file> | p.<page> | <method>' or 'derived: <rule>'. product_id is repeated as the row key."],
        ["Methods: table = pdfplumber ruled table; words = word coordinates; text = pypdf layout text; "
         "summary_regex = regex on the summary paragraph; derived = computed from other values."],
        ["Modules_View / Systems_View: Products filtered to System-on-Modules / everything else, empty columns removed."],
        ["Specs_Long: one row per extracted spec (the audit trail and source of truth), verbatim value plus parsed numbers."],
        ["Compatibility: product -> compatible module family / module. catalog_modules_in_same_family lists the "
         "catalog's System-on-Modules in that family; match_note says whether the exact module has a datasheet here, "
         "and warns when a partner system's memory differs from every catalog module in its family."],
        ["QA_Flags: automatic checks (error / warn / info). Data is never silently corrected."],
        ["Run_Log: one row per input file: hash, pages, rows per strategy, status."],
        ["Super mode: columns ending in _super (or power_super_*) hold the 'Super mode' figure; base columns hold the base figure."],
        ["AI performance: ai_perf_tops (INT8), fp4_tflops and fp32_tflops are different measures and are never merged."],
        [""],
        ["Column dictionary (Products)"],
    ]
    for r in intro:
        ws.append(r)
    for row in (4, 16):
        ws.cell(row=row, column=1).font = Font(bold=True, size=12)
    hdr_row = ws.max_row + 1
    ws.append(DICT_COLUMNS)
    for c in ws[hdr_row]:
        c.font, c.fill = HEADER_FONT, HEADER_FILL
    for r in column_dictionary(cat):
        ws.append([r[c] for c in DICT_COLUMNS])
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 8
    ws.column_dimensions["C"].width = 8
    ws.column_dimensions["D"].width = 110
    ws.column_dimensions["E"].width = 20

    # 2-3. Products + Products_Sources
    _write_table(wb.create_sheet("Products"), cat.columns, cat.products, freeze="C2", max_width=45)
    _write_table(wb.create_sheet("Products_Sources"), cat.columns, cat.sources, freeze="C2", max_width=45)

    # 4-5. Views
    som = [p for p in cat.products if p.get("category") == "System-on-Module"]
    sysv = [p for p in cat.products if p.get("category") != "System-on-Module"]
    _write_table(wb.create_sheet("Modules_View"), _non_empty_cols(cat.columns, som), som, freeze="C2", max_width=45)
    _write_table(wb.create_sheet("Systems_View"), _non_empty_cols(cat.columns, sysv), sysv, freeze="C2", max_width=45)

    # 6-9
    _write_table(wb.create_sheet("Specs_Long"), SPECS_LONG_COLUMNS, cat.specs_long)
    _write_table(wb.create_sheet("Compatibility"), COMPAT_COLUMNS, cat.compatibility)
    _write_table(wb.create_sheet("QA_Flags"), QA_COLUMNS, flags, max_width=120)
    for r in run_log:
        r["run_timestamp"] = timestamp
        r["pipeline_version"] = PIPELINE_VERSION
    _write_table(wb.create_sheet("Run_Log"), RUN_LOG_COLUMNS, run_log, max_width=70)

    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
