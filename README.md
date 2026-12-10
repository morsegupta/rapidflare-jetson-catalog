# Rapidflare Jetson Catalog

A deterministic pipeline that turns 20 NVIDIA Jetson / IGX module and partner-system datasheet PDFs into one multi-sheet Excel catalog: [`output/jetson_catalog.xlsx`](output/jetson_catalog.xlsx). Every value records its source file and page. The pipeline makes no LLM or AI model calls.

Built for a Rapidflare pre-sales demo for the "NVIDIA Marketplace" prospect.

## How to run

Requires Python 3.10+. There are no system binaries (no pdftotext, no OCR).

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# put the datasheets in data/raw/ (gitignored), or point --input at the zip
python -m src.pipeline --input data/raw --output output/jetson_catalog.xlsx
python -m src.pipeline --input fde-datasheets.zip --output output/jetson_catalog.xlsx --strict

pytest -q
```

Flags:
- `--strict` exits with code 1 if any file FAILED or any `error` QA flag exists.
- `--verbose` turns on DEBUG logging.

The run ends with a console summary: files OK/failed, row counts and flags by severity.

Each run also writes agent-ready CSVs and `catalog_for_agent.md` to `output/agent_knowledge/` (override with `--csv-dir`). See [Agent CSVs and Markdown](#agent-csvs-and-markdown).

Tests:
- With PDFs in `data/raw/`, the tests rebuild the catalog and also check that the three extraction strategies agree on every file.
- On a fresh clone without PDFs, they run against the committed xlsx. The PDF-only tests are skipped.

Current result: 20/20 files OK, 466/466 table rows, 0 errors, 5 warnings, 19 info flags. 160 tests pass.

## End-to-end workflow

```mermaid
flowchart TD
    IN["data/raw/*.pdf  or  fde-datasheets.zip"] --> COL["collect_pdfs<br/>unzip (.pdf only, skip __MACOSX/hidden)<br/>sort by file name"]
    COL --> LOOP{{"for each file<br/>(try/except: a bad file is FAILED, run continues)"}}
    LOOP --> PG{{"for each page"}}
    PG --> OCR{"text layer?"}
    OCR -- no --> NOCR["flag NEEDS_OCR, skip page"]
    OCR -- yes --> TS["page 1: title = largest bold text<br/>summary = body text above 'Specifications'"]
    TS --> A["A: pdfplumber find_tables()<br/>header matched by text"]
    TS --> B["B: word coordinates<br/>columns from header x-positions"]
    TS --> C["C: pypdf layout text<br/>split on 2+ spaces"]
    A & B --> CMP{"A == B row by row?"}
    CMP -- yes --> HI["use A, confidence high"]
    CMP -- no --> MED["use A, confidence medium<br/>diff to QA_Flags"]
    A -. "A fails" .-> UB["use B (medium)"]
    B -. "B fails" .-> UC["use C (low)"]
    C --> REC["row-count reconciliation A/B/C -> Run_Log"]
    HI & MED & UB & UC --> MAP["schema.py SCHEMA<br/>normalise text, parse numbers only for whitelisted types,<br/>Super-mode twins, unknown attrs -> other__*"]
    TS --> SUM["summary.py regex<br/>price, P/N, CPU model, FP16, flags<br/>(summary__* columns only)"]
    MAP & SUM --> CAT["catalog.py<br/>Products + Products_Sources + Specs_Long + Compatibility<br/>derived: manufacturer, category, platform"]
    CAT --> QA["qa.py<br/>row counts, summary vs table, logic, data smells"]
    QA --> XL["writer.py -> output/jetson_catalog.xlsx (9 sheets)"]
    QA --> CSV["writer.py -> output/agent_knowledge/*.csv<br/>(5 sheets + Column_Dictionary)"]
    QA --> MD["agent_md.py -> output/agent_knowledge/catalog_for_agent.md"]
```

## Catalog format and why

The catalog is one `.xlsx` file. Its sheets, in order:

| Sheet | What | Why |
|---|---|---|
| README | How to read the workbook. Column dictionary: unit, type, description, how many products have a value. | The agent (and a human) can learn the format from the file itself. |
| Products | One row per product (20), ~100 normalised columns. | Wide format for filtering and "which product fits X" questions. |
| Products_Sources | Same shape as Products. Each cell holds the source of the matching value: `file \| p.N \| method` or `derived: <rule>`. | "Where is this in the datasheet" becomes a cell lookup. Provenance for every value, readable by an agent. |
| Modules_View / Systems_View | Products split into SoMs vs systems/kits, with empty columns dropped. | The two product worlds have different specs. Each view only shows columns that apply. |
| Specs_Long | One row per extracted spec: 466 table rows + 20 summary rows. Verbatim value plus parsed num/min/max/unit, page, method, confidence. | The audit trail and source of truth. Nothing is lost here, even attributes the schema doesn't know. |
| Compatibility | One row per product × compatible module family/module. `catalog_modules_in_same_family` lists the catalog's SoMs in that family. `match_note` says whether the exact module has a datasheet here, and warns when a partner system's memory differs from every catalog module in its family. | Answers "which systems can run an Orin NX?" without string matching, and keeps the agent from equating a family match with an exact module match. |
| QA_Flags | severity / product / check / detail / file / page | The agent can warn about EOL parts, gaps and inconsistencies instead of hiding them. |
| Run_Log | Per file: sha256, pages, rows per strategy (A/B/C), expected rows, status. Plus the timestamp and version. | Reproducibility. This is the only sheet with a timestamp. |

Design rules:
- **Blank cells.** A blank cell means "not stated in the datasheet". A `0` or `FALSE` is only written when the datasheet says so (e.g. `Tensor Cores = 0`).
- **Different measures stay in separate columns.** These look similar but are never merged:
  - INT8 TOPS, FP4 TFLOPS and FP32 TFLOPS
  - TTP temperature, junction temperature and device operating temperature
  - power envelope (W), max power consumption (W), power input (V) and PoE budget (W)
- **Super mode.** Super-mode figures go in `<col>_super` (and `power_super_min_w/max_w`). They never overwrite base figures.
- **Numeric whitelist.** Numbers are only parsed for attributes typed numeric in [`src/schema.py`](src/schema.py). For example, `5 ~ 500 Hz` inside a vibration rating stays text.
- **Summary facts.** Facts taken from the summary paragraph go only in `summary__*` columns, so they can't overwrite a table value. They are marked `summary_regex`.

## Agent CSVs and Markdown

`output/agent_knowledge/` holds the agent-facing data as plain CSV, so it can be uploaded to a Claude Project or loaded by any tool without Excel:

| File | Same as |
|---|---|
| `Products.csv` | Products sheet |
| `Products_Sources.csv` | Products_Sources sheet (same rows and columns as Products.csv) |
| `Specs_Long.csv` | Specs_Long sheet |
| `Compatibility.csv` | Compatibility sheet |
| `QA_Flags.csv` | QA_Flags sheet |
| `Column_Dictionary.csv` | Column dictionary from the README sheet: column, unit, type, description, products_with_value |

Format:
- UTF-8 without a BOM, comma-separated, with a header row. Values with commas are quoted.
- A blank cell means "not stated in the datasheet", as in the workbook.
- Booleans are written as `TRUE` / `FALSE`.

The CSVs come from the same in-memory data as the workbook in the same run. `tests/test_csv.py` checks that every cell matches the xlsx.

`catalog_for_agent.md` is the same data as one Markdown document, for an agent knowledge base that reads text better than tables:
- **One section per product:** name, category, manufacturer, platform and lifecycle ("not stated" when blank), then the summary paragraph.
- **A spec table per product** with attribute, value (verbatim), mode (base/super), source file and page. It covers all 466 table rows plus the 20 summary-regex values, which are marked `(summary)`.
- **The Compatibility rows**, with `match_note`.
- **The QA flags** of severity `warn` and `info`.

It has no timestamp, and products and rows keep catalog order, so the same input gives a byte-identical file. `tests/test_agent_md.py` checks completeness against Specs_Long, the Compatibility and QA tables, the `(summary)` marking and pipe escaping.

## Fallback strategy

Every page runs three independent extractors:

1. **A, the primary: pdfplumber `find_tables()`.** It finds the table whose header reads `Spec type | Attribute | Value`, matched by text and not by position, so a reordered column still works. Repeated headers on page 2 are dropped. Each row keeps its real page number.
2. **B, fallback 1: pdfplumber word coordinates.** Column boundaries come from the x-positions of the header words. Lines are grouped by `top`, and only words at the table's font size are kept, which drops the title, summary and `Page N` footer. A line with an empty Spec-type column continues the previous row.
3. **C, fallback 2: pypdf layout text.** Each line is split on runs of 2+ spaces, and each field is assigned to a column by its character offset against the header.

How the results are combined:
- A and B are compared row by row on normalised text. If they agree, the rows get confidence **high**. If they disagree, A is used, the rows get **medium**, and the diff goes to QA_Flags.
- If A fails, B is used (**medium**). If B also fails, C is used (**low**).
- C also runs on every page as an independent row count. All 20 files give A = B = C = the expected count.
- If a later page has a table but no header, the column layout from the previous page is reused, so a continued table without a repeated header is still read.
- A page with no text layer is flagged `NEEDS_OCR`.
- A file that every strategy fails on is marked `FAILED` in Run_Log, and the run continues. This is tested with a corrupt PDF.

## Where extraction fell short

- **Summary paragraphs are mined only by a short list of regexes.** Facts outside that list stay only in `summary_text`. Examples:
  - "reference carrier compatible with all Orin NX/Orin Nano modules" (Orin Nano Super DK)
  - "4x 25GbE", "safety MCU" wording variants
  - "-25 to +80 °C" in a summary
- **The summary cross-check covers only a few kinds of number:** TOPS, FP4 TFLOPS, GB, GB/s, CUDA/Tensor cores and W. It does not check CPU core counts. TX2's "4-core Cortex-A57" vs its 6 CPU cores is correct (2 Denver + 4 A57), but a naive rule would flag it.
- **Part numbers** are matched by NVIDIA's `###-#####-####-###` P/N shape only.
- **`AI Performance Basis` is stated for only 2 of 20 products.** For the rest, `ai_perf_tops` is "INT8 TOPS" by column name only, and whether it is sparse or dense is unknown. Some summaries say "(sparse)", but that is not copied into the basis column.
- **Units.** When a value has no unit and the attribute name has none either, the schema unit is applied and an `info` flag is raised. That never happens in this data set.
- **Single values in range columns.** A single value in a range column (e.g. `60 W` for a power envelope) is stored as min = max, with an `info` flag. That doesn't happen in this data set either.

## What would break with a different datasheet layout

The template is ReportLab, with a 3-column ruled table and a bold title. What happens if the layout changes:

| Change | Effect |
|---|---|
| Different header words (e.g. `Parameter / Spec / Value`) | A, B and C all fail to find the table, and the file is FAILED. The fix is to add header aliases in `extract.py`. |
| 2-column or 4+-column tables (e.g. Min/Typ/Max), or merged cells | A finds no 3-column header. B and C assign columns wrongly. |
| Multi-column page layouts, or tables split side-by-side | B and C read lines across both halves. |
| Scanned PDFs | Pages are flagged `NEEDS_OCR` and nothing is extracted (OCR is out of scope by rule). |
| Specs in prose, bullet lists or footnotes instead of a table | Only `summary_text` and the regexes capture them. |
| New attribute names (`TDP` instead of `Power Envelope`) or new units (`TB`, `mW`, `°F`) | Values are kept but land in `other__*` columns or as raw text with a `unit_mismatch` flag. Nothing is dropped, but nothing is normalised either until `SCHEMA` gets the new mapping. |
| A title that isn't the largest bold text | The first-line fallback is used, and a `title_fallback` warning is raised. |
| Footers or notes at the table's font size | B could read them as continuation lines. A and C would then disagree with B, and the diff is flagged. |

## Where an LLM would have helped

These would all be offline steps whose output a human reviews. None of them belong inside the deterministic pipeline.

- **Schema mapping for new vendors.** Proposing `SCHEMA` entries for unmapped attributes (`TDP` → `power_max_w`) and unit conversions, for a human to approve.
- **Summary mining.** Pulling the long tail of facts out of free-text summaries, e.g. compatibility claims ("all Orin NX/Orin Nano modules"), interfaces ("QSFP28 4x25GbE", "5GbE RJ45") and sparse/dense qualifiers. The output would go into the reviewed `summary__*` columns with provenance.
- **Odd layouts.** Recognising table layouts it hasn't seen (2-column, Min/Typ/Max, merged cells) and proposing extraction rules.
- **Reviewing QA flags.** Triaging flags, e.g. deciding whether shock = vibration is a copy error or genuinely the same standard pair.

## What I noticed reviewing the catalog

All of these are raised automatically in QA_Flags.

- **AI Blox MX1010-1: Shock Rating and Vibration Rating are the same text.** Both read `EN 60068-2-6/EN 60068-2-27`. Part 2-6 is vibration and 2-27 is shock, so one combined string was probably copied into both fields. *(warn)*
- **Seeed reComputer J2012: Cooling = Fanless, but Operating Temp Condition = "Requires airflow".** A customer could read "fanless" as "no airflow needed". *(warn)*
- **Orin Nano Super DK and IGX Thor DK Mini list a module connector as their form factor.** The values are `260-pin SO-DIMM` and `699-pin B2B`. That describes the module, not the kit. *(warn)*
- **IGX Orin 700 has no Power row at all.** The only power figure is in the summary: "up to 125 W without dGPU". Its table TOPS (1,705) also appears to include a discrete GPU, because the module-level compute rows match the AGX Orin 64GB (2048 CUDA, 64 Tensor). The datasheet does not say this explicitly. *(warn + info)*
- **EOL products: Jetson TX2, Neousys NRU-120S, Seeed J2012.** The agent should warn before recommending them. *(info)*
- **Summaries quote Super-mode numbers.** Orin NX ("157 TOPS"), Orin Nano ("67 TOPS", "7–25W", "102 GB/s") and Aetina ("117 TOPS") all match the `_super` columns, not the base ones. An agent answering from the summary alone would overstate base performance. *(info)*
- **Jetson Nano, TX2, IGX T5000 and IGX Thor DK Mini have no INT8 TOPS row.** Their TOPS cells are blank, not 0. Nano and TX2 publish FP32 (and FP16 in the summary). The IGX parts publish FP4 TFLOPS. *(info)*
- **Some modules are missing from the catalog.** Aetina ships "Jetson Orin NX 8GB", but only the 16GB is in the catalog. The IGX Orin module family has no SoM datasheet. *(info)*
- **Family matches that are not variant matches.** Aetina (8 GB, Orin NX family) and Vecow EAC-2100 (8 GB, Xavier NX family) have less memory than the only catalog module in their family (16 GB each). They most likely ship the 8GB variant, which has no datasheet here, so the catalog module's specs should not be quoted for them. *(info)*
- Not flagged, but worth knowing:
  - Orin Nano 8GB and the Orin Nano Super DK have a Super-mode FP32 figure but no base FP32 figure.
  - Orin NX 16GB has the same memory bandwidth in base and Super mode (102 GB/s).
  - Neousys (AGX Xavier 32GB) quotes 22 TOPS "dense", while the AGX Xavier 32GB module datasheet says 32 TOPS. This is a basis difference, not necessarily an error, and it is why `ai_perf_basis` is kept.

## What I'd change

- Header aliases and a small per-vendor layout profile (header words, column count), so non-ReportLab datasheets work.
- A reviewed mapping file (YAML) instead of a Python dict, so non-engineers can add attributes.
- Normalise list values (certifications, mounting types, M.2 keys) into child tables, so they can be filtered ("all systems with EN50155").
- Record the bounding box of each value as well as the page, so the agent can highlight the exact cell in the PDF.
- Unit conversion with explicit rules (TB → GB, °F → °C), logged in Specs_Long.
- A golden-file regression test on the full Products sheet, diffed in CI.

## Repo layout

```
src/
  pipeline.py   CLI: orchestration, per-file try/except, Run_Log, console summary
  extract.py    strategies A/B/C, title/summary by font, A-vs-B comparison
  normalize.py  whitespace/unicode, numbers, ranges, dims, bools, Ethernet
  schema.py     SCHEMA mapping, numeric whitelist, spec-type vocabulary, column order
  catalog.py    raw rows -> Products / Products_Sources / Specs_Long / Compatibility
  summary.py    summary regex extractor + numbers for the cross-check
  qa.py         QA checks (never modify data)
  writer.py     openpyxl workbook writer + agent CSV export
  agent_md.py   catalog_for_agent.md renderer
tests/
  test_normalize.py  one test per edge case in the brief
  test_extract.py    A == B == C on all 20 files, split tables, zip input, bad file
  test_golden.py     hand-verified values + source pages, counts, invariants
  test_csv.py        agent CSVs match the workbook cell for cell
  test_agent_md.py   catalog_for_agent.md is complete and deterministic
output/jetson_catalog.xlsx   the generated catalog (committed)
output/agent_knowledge/      the same data as UTF-8 CSVs + catalog_for_agent.md for the demo agent (committed)
data/raw/                    datasheet PDFs (gitignored, not committed)
```
