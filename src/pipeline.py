"""CLI entry point.

    python -m src.pipeline --input data/raw --output output/jetson_catalog.xlsx
    python -m src.pipeline --input fde-datasheets.zip --output output/jetson_catalog.xlsx --strict
"""
from __future__ import annotations

import argparse
import datetime as _dt
import logging
import sys
import tempfile
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath

from .agent_md import write_agent_markdown
from .catalog import build_catalog
from .extract import FileExtraction, extract_file, file_prefix, product_id_from_filename
from .qa import run_all
from .schema import KNOWN_ROW_COUNTS
from .writer import write_agent_csvs, write_workbook

log = logging.getLogger("pipeline")


def _is_hidden(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return any(p.startswith(".") or p == "__MACOSX" for p in parts)


def collect_pdfs(input_path: Path, tmp: Path) -> list[Path]:
    """Return PDFs sorted by file name. A .zip is unpacked into tmp (only .pdf
    members, flattened to their base name, so paths in the zip can't escape)."""
    if input_path.is_file() and input_path.suffix.lower() == ".zip":
        with zipfile.ZipFile(input_path) as z:
            for info in z.infolist():
                if info.is_dir() or _is_hidden(info.filename) or not info.filename.lower().endswith(".pdf"):
                    continue
                target = tmp / PurePosixPath(info.filename).name
                target.write_bytes(z.read(info))
        base = tmp
    elif input_path.is_dir():
        base = input_path
    else:
        raise SystemExit(f"--input must be a folder or a .zip: {input_path}")
    pdfs = [p for p in base.rglob("*") if p.is_file() and p.suffix.lower() == ".pdf"
            and not _is_hidden(str(p.relative_to(base)))]
    return sorted(pdfs, key=lambda p: p.name)


def default_csv_dir(output: Path) -> Path:
    return output.parent / "agent_knowledge"


def run(input_path: Path, output: Path, csv_dir: Path | None = None
        ) -> tuple[list[FileExtraction], list[dict], object]:
    with tempfile.TemporaryDirectory() as td:
        pdfs = collect_pdfs(input_path, Path(td))
        log.info("Found %d PDF(s) in %s", len(pdfs), input_path)
        extractions = []
        for p in pdfs:
            try:
                fx = extract_file(p)
            except Exception as e:                     # noqa: BLE001 - one bad file never stops the run
                log.exception("%s: extraction crashed", p.name)
                fx = FileExtraction(file=p.name, product_id=product_id_from_filename(p.name), status="FAILED")
                fx.flag("error", "file_failed", f"Extraction crashed: {type(e).__name__}: {e}")
            log.info("%-60s %-10s rows=%-3d %s", p.name, fx.status, len(fx.rows), " ".join(fx.strategy_per_page))
            extractions.append(fx)

    cat = build_catalog(extractions)
    flags = run_all(cat, extractions)

    warn_by_file = Counter(f["source_file"] for f in flags if f["severity"] in ("warn", "error"))
    run_log = []
    for fx in extractions:
        exp = KNOWN_ROW_COUNTS.get(file_prefix(fx.file))
        status = fx.status
        if status == "OK" and exp is not None and len(fx.rows) != exp:
            status = "ROW_COUNT_MISMATCH"
        run_log.append({
            "file": fx.file, "sha256": fx.sha256, "pages": fx.pages, "rows_extracted": len(fx.rows),
            "expected_rows": exp,
            "rows_by_strategy": f"A={fx.rows_by_strategy['A']} B={fx.rows_by_strategy['B']} C={fx.rows_by_strategy['C']}",
            "strategy_used_per_page": " ".join(fx.strategy_per_page), "status": status,
            "warnings_count": warn_by_file.get(fx.file, 0),
        })
    ts = _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()
    write_workbook(output, cat, flags, run_log, ts)
    csv_dir = csv_dir or default_csv_dir(output)
    written = write_agent_csvs(csv_dir, cat, flags)
    log.info("Wrote %d agent CSVs to %s", len(written), csv_dir)
    md = write_agent_markdown(csv_dir / "catalog_for_agent.md", cat, flags)
    log.info("Wrote %s", md)
    return extractions, flags, cat


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Datasheet PDFs -> Excel product catalog (deterministic, no LLM)")
    ap.add_argument("--input", required=True, type=Path, help="Folder of PDFs or a .zip")
    ap.add_argument("--output", required=True, type=Path, help="Output .xlsx path")
    ap.add_argument("--csv-dir", type=Path, default=None,
                    help="Folder for the agent CSVs (default: <output folder>/agent_knowledge)")
    ap.add_argument("--strict",action="store_true", help="Exit 1 if any file FAILED or any error-severity flag")
    ap.add_argument("--verbose", action="store_true", help="DEBUG logging")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(levelname)s %(name)s: %(message)s")
    for noisy in ("pdfminer", "pypdf", "pdfplumber"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    csv_dir = args.csv_dir or default_csv_dir(args.output)
    extractions, flags, cat = run(args.input, args.output, csv_dir)

    ok = sum(1 for f in extractions if f.status == "OK")
    failed = [f.file for f in extractions if f.status == "FAILED"]
    table_rows = sum(len(f.rows) for f in extractions)
    sev = Counter(f["severity"] for f in flags)
    print("\n=== Run summary ===")
    print(f"Files: {len(extractions)}  OK: {ok}  FAILED: {len(failed)}  other: {len(extractions) - ok - len(failed)}")
    print(f"Products: {len(cat.products)}  Table spec rows: {table_rows}  Specs_Long rows: {len(cat.specs_long)}")
    print(f"QA flags: error={sev.get('error', 0)} warn={sev.get('warn', 0)} info={sev.get('info', 0)}")
    print(f"Output: {args.output}")
    print(f"Agent CSVs + catalog_for_agent.md: {csv_dir}/")
    if failed:
        print("FAILED:", ", ".join(failed))
    if args.strict and (failed or sev.get("error", 0)):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
