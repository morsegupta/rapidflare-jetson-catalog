"""Automatic QA checks. They only ever ADD flags; data is never "fixed".

Every rule is generic (column- or text-based), not a per-product exception.
"""
from __future__ import annotations

from .catalog import Catalog
from .extract import FileExtraction, file_prefix
from .normalize import norm_key
from .schema import KNOWN_ROW_COUNTS
from .summary import summary_numbers

SEVERITY_ORDER = {"error": 0, "warn": 1, "info": 2}


def _flag(sev, pid, check, detail, file=None, page=None):
    return {"severity": sev, "product_id": pid, "check": check, "detail": detail,
            "source_file": file, "source_page": page}


def _page(src: str | None):
    """'X.pdf | p.2 | table' -> 2"""
    if src and "| p." in src:
        try:
            return int(src.split("| p.")[1].split("|")[0])
        except ValueError:
            return None
    return None


def check_row_counts(extractions: list[FileExtraction]) -> list[dict]:
    out = []
    for fx in extractions:
        n = len(fx.rows)
        a, b, c = fx.rows_by_strategy["A"], fx.rows_by_strategy["B"], fx.rows_by_strategy["C"]
        if len({a, b, c}) > 1:
            out.append(_flag("warn", fx.product_id, "row_count_reconciliation",
                             f"Strategies disagree on row count: table={a} words={b} text={c}", fx.file))
        exp = KNOWN_ROW_COUNTS.get(file_prefix(fx.file))
        if exp is not None and n != exp:
            out.append(_flag("error", fx.product_id, "row_count_expected",
                             f"Extracted {n} rows, expected {exp}", fx.file))
    return out


def check_summary_vs_table(cat: Catalog) -> list[dict]:
    out = []
    for p, s in zip(cat.products, cat.sources):
        text = p.get("summary_text")
        if not text:
            continue
        seen = set()
        for kind, match, nums, cols in summary_numbers(text):
            if (kind, match) in seen:
                continue
            seen.add((kind, match))
            table_vals = {c: p.get(c) for c in cols if isinstance(p.get(c), (int, float))
                          and not isinstance(p.get(c), bool)}
            page = _page(s.get("summary_text"))
            if not table_vals:
                out.append(_flag("info", p["product_id"], "summary_only_fact",
                                 f"Summary states '{match}' ({kind}); the table has no {kind} value to compare",
                                 p.get("source_file"), page))
                continue
            for n in nums:
                hits = [c for c, v in table_vals.items() if abs(float(v) - n) < 1e-9]
                if not hits:
                    out.append(_flag("warn", p["product_id"], "summary_table_mismatch",
                                     f"Summary '{match}' ({kind}): {n:g} matches no table value "
                                     f"({', '.join(f'{c}={v}' for c, v in table_vals.items())})",
                                     p.get("source_file"), page))
                elif all(h.endswith("_super") or "_super_" in h for h in hits):
                    out.append(_flag("info", p["product_id"], "summary_uses_super_mode",
                                     f"Summary '{match}' matches the Super-mode value ({', '.join(hits)}), "
                                     f"not the base value", p.get("source_file"), page))
    return out


_SUPER_PAIRS = [("ai_perf_tops", "ai_perf_tops_super"), ("fp32_tflops", "fp32_tflops_super"),
                ("memory_bw_gbps", "memory_bw_gbps_super"), ("power_max_w", "power_super_max_w")]
_RANGES = [("power_min_w", "power_max_w"), ("power_super_min_w", "power_super_max_w"),
           ("power_input_min_v", "power_input_max_v"), ("op_temp_min_c", "op_temp_max_c")]
_BOOL_COUNT = [("has_poe", "poe_ports"), ("has_can", "can_ports"), ("has_m2", "m2_slot_count"),
               ("has_mpcie", "mini_pcie_slots"), ("has_dio", "dio_total"), ("has_serial", "serial_ports")]


def check_logic(cat: Catalog) -> list[dict]:
    out = []
    for p, s in zip(cat.products, cat.sources):
        pid, f = p["product_id"], p.get("source_file")
        for lo, hi in _RANGES:
            if p.get(lo) is not None and p.get(hi) is not None and p[lo] > p[hi]:
                out.append(_flag("error", pid, "range_min_gt_max", f"{lo}={p[lo]} > {hi}={p[hi]}", f, _page(s.get(lo))))
        for base, sup in _SUPER_PAIRS:
            if p.get(base) is not None and p.get(sup) is not None and p[sup] < p[base]:
                out.append(_flag("warn", pid, "super_below_base", f"{sup}={p[sup]} < {base}={p[base]}", f, _page(s.get(sup))))
        for b, c in _BOOL_COUNT:
            if p.get(b) is True and p.get(c) == 0:
                out.append(_flag("warn", pid, "bool_count_conflict", f"{b}=TRUE but {c}=0", f, _page(s.get(c))))
            if p.get(b) is False and isinstance(p.get(c), int) and p[c] > 0:
                out.append(_flag("warn", pid, "bool_count_conflict", f"{b}=FALSE but {c}={p[c]}", f, _page(s.get(c))))
    return out


def check_smells(cat: Catalog) -> list[dict]:
    out = []
    by_pid = {}
    for r in cat.specs_long:
        by_pid.setdefault(r["product_id"], []).append(r)
    for p, s in zip(cat.products, cat.sources):
        pid, f = p["product_id"], p.get("source_file")
        sh, vi = p.get("shock_rating"), p.get("vibration_rating")
        if sh and vi and norm_key(sh) == norm_key(vi):
            out.append(_flag("warn", pid, "shock_equals_vibration",
                             f"Shock Rating and Vibration Rating have identical text ('{sh}'); likely a copy error",
                             f, _page(s.get("shock_rating"))))
        cool, cond = p.get("cooling") or "", p.get("op_temp_condition") or ""
        if "fanless" in cool.lower() and "airflow" in cond.lower():
            out.append(_flag("warn", pid, "fanless_needs_airflow",
                             f"Cooling = '{cool}' but Operating Temp Condition = '{cond}'",
                             f, _page(s.get("op_temp_condition"))))
        ff = p.get("form_factor") or ""
        if "pin" in ff.lower() and p.get("category") in ("Developer Kit", "Board Kit"):
            out.append(_flag("warn", pid, "kit_form_factor_is_module",
                             f"{p['category']} has Form Factor '{ff}': form factor likely describes the module, not the kit",
                             f, _page(s.get("form_factor"))))
        if norm_key(p.get("lifecycle_status")) == "eol":
            out.append(_flag("info", pid, "lifecycle_eol",
                             "Lifecycle Status = EOL: warn customers before recommending",
                             f, _page(s.get("lifecycle_status"))))
        rows = [r for r in by_pid.get(pid, []) if r["extraction_method"] != "summary_regex"]
        if rows and not any(r["spec_type"] == "Power" for r in rows):
            note = f" Summary says: '{p['summary__power_note']}'." if p.get("summary__power_note") else ""
            out.append(_flag("warn", pid, "no_power_in_table", f"No Power row in the spec table.{note}", f))
        if p.get("category") != "Partner System" and p.get("ai_perf_tops") is None:
            other = [c for c in ("fp4_tflops", "fp32_tflops", "fp32_tflops_super") if p.get(c) is not None]
            out.append(_flag("info", pid, "no_int8_tops",
                             "No 'Max AI Performance (TOPS)' row (left blank, not 0)"
                             + (f"; available: {', '.join(other)}" if other else ""), f))
    for r in cat.compatibility:
        if r["relation"] == "module" and not r["module_in_catalog"]:
            out.append(_flag("info", r["product_id"], "module_not_in_catalog", r["match_note"],
                             None, _page(r["source"])))
        if r["relation"] == "module_family" and not r["catalog_modules_in_same_family"]:
            out.append(_flag("info", r["product_id"], "family_not_in_catalog",
                             f"No System-on-Module of family '{r['compatible_with']}' in this catalog",
                             None, _page(r["source"])))
        if r["relation"] == "module_family" and r["match_note"]:
            out.append(_flag("info", r["product_id"], "family_memory_mismatch",
                             f"{r['compatible_with']}: {r['match_note']} "
                             f"(catalog: {r['catalog_modules_in_same_family']})",
                             None, _page(r["source"])))
    return out


def run_all(cat: Catalog, extractions: list[FileExtraction]) -> list[dict]:
    flags = list(cat.flags)
    flags += check_row_counts(extractions)
    flags += check_summary_vs_table(cat)
    flags += check_logic(cat)
    flags += check_smells(cat)
    # Fill source_file where a check only had the product.
    files = {p["product_id"]: p.get("source_file") for p in cat.products}
    for fl in flags:
        fl["source_file"] = fl.get("source_file") or files.get(fl["product_id"])
    flags.sort(key=lambda x: (SEVERITY_ORDER.get(x["severity"], 9), x["product_id"] or "", x["check"],
                              x["source_page"] or 0, x["detail"]))
    return flags
