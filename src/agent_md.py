"""Render the catalog as one Markdown file for an LLM agent's knowledge base.

Deterministic: no timestamps, products in catalog order (sorted by file name),
specs in extraction order. Every spec row from Specs_Long appears exactly once.
"""
from __future__ import annotations

from pathlib import Path

from .catalog import Catalog

SPEC_HEADER = "| Attribute | Value | Mode | Source file | Page |"
COMPAT_HEADER = ("| Product | Relation | Compatible with | Catalog modules in same family | "
                 "Module in catalog | Match note | Source |")
QA_HEADER = "| Severity | Product | Check | Detail | Source file | Page |"
QA_SEVERITIES = ("warn", "info")


def _cell(v) -> str:
    if v is None or v == "":
        return ""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    return str(v).replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def _row(values) -> str:
    return "| " + " | ".join(_cell(v) for v in values) + " |"


def _sep(n: int) -> str:
    return "|" + "---|" * n


def render_markdown(cat: Catalog, flags: list[dict]) -> str:
    names = {p["product_id"]: p.get("product_name") or p["product_id"] for p in cat.products}
    specs: dict[str, list[dict]] = {}
    for r in cat.specs_long:
        specs.setdefault(r["product_id"], []).append(r)

    out: list[str] = [
        "# NVIDIA Jetson / IGX product catalog (agent knowledge)",
        "",
        "Built by a deterministic pipeline (no LLM) from 20 datasheet PDFs. Same data as `jetson_catalog.xlsx`.",
        "",
        "How to read this file:",
        "- One section per product. The spec table lists every row of the datasheet's spec table, verbatim, "
        "with its source file and page.",
        "- Values marked `(summary)` come from the summary paragraph (regex), not from the spec table.",
        "- Mode `super` is the datasheet's \"Super mode\" figure; `base` is the normal figure.",
        "- If an attribute is not listed for a product, the datasheet does not state it. Do not assume 0 or No.",
        "- INT8 TOPS, FP4 TFLOPS and FP32 TFLOPS are different measures; never compare them directly.",
        "- Check the Compatibility and QA flags sections before recommending a product.",
        "",
        f"## Products ({len(cat.products)})",
        "",
    ]
    for p in cat.products:
        pid = p["product_id"]
        out += [
            f"### {names[pid]}",
            "",
            f"- Product ID: {_cell(pid)}",
            f"- Category: {_cell(p.get('category')) or 'not stated'}",
            f"- Manufacturer: {_cell(p.get('manufacturer')) or 'not stated'}",
            f"- Platform: {_cell(p.get('platform')) or 'not stated'}",
            f"- Lifecycle: {_cell(p.get('lifecycle_status')) or 'not stated'}",
            f"- Source file: {_cell(p.get('source_file'))}",
            f"- Summary: {_cell(p.get('summary_text')) or 'none'}",
            "",
            SPEC_HEADER,
            _sep(5),
        ]
        for r in specs.get(pid, []):
            summary = r["extraction_method"] == "summary_regex"
            attr = f"{r['attribute_raw']} (summary)" if summary else r["attribute_raw"]
            out.append(_row([attr, r["value_raw"], r["mode"], r["source_file"], r["source_page"]]))
        out.append("")

    out += [f"## Compatibility ({len(cat.compatibility)})", "",
            "`module_family` rows: the product supports that module family. `module` rows: the exact module "
            "the datasheet names. A family match is not an exact module match: read the match note.", "",
            COMPAT_HEADER, _sep(7)]
    for r in cat.compatibility:
        out.append(_row([names.get(r["product_id"], r["product_id"]), r["relation"], r["compatible_with"],
                         r["catalog_modules_in_same_family"], r["module_in_catalog"], r["match_note"],
                         r["source"]]))
    out.append("")

    qa = [f for f in flags if f["severity"] in QA_SEVERITIES]
    out += [f"## QA flags ({len(qa)})", "",
            "Automatic checks on the catalog. `warn` = likely datasheet problem or ambiguity to mention to the "
            "customer; `info` = context the agent should know.", "",
            QA_HEADER, _sep(6)]
    for f in qa:
        out.append(_row([f["severity"], names.get(f["product_id"], f["product_id"]), f["check"], f["detail"],
                         f["source_file"], f["source_page"]]))
    out.append("")
    return "\n".join(out)


def write_agent_markdown(path: Path, cat: Catalog, flags: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_markdown(cat, flags))
    return path
