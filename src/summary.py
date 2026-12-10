"""Small, explicit regex extractor for facts that only appear in the summary
paragraph (price, part numbers, CPU model, FP16 figure, feature flags).

Results go ONLY to summary__* columns, so a summary value can never overwrite
a table value. Every pattern is listed here; nothing is inferred.
"""
from __future__ import annotations

import re

from .normalize import clean_num, norm_text, to_number

_PRICE = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)")
_PN = re.compile(r"\b(\d{3}-\d{5}-\d{4}-\d{3})\b")
_CPU = re.compile(r"\b(Cortex-A\d+[A-Z]*|Neoverse-[A-Z]\d+[A-Z]*|Carmel|Denver)\b")
_FP16 = re.compile(r"\b(\d+(?:\.\d+)?\s*(?:GFLOPS|TFLOPS)\s+FP16)\b")
_POWER_NOTE = re.compile(r"\bup to \d+(?:\.\d+)?\s?W\b(?:\s+(?:with|without)\s+dGPU)?", re.IGNORECASE)
_UNTIL = re.compile(r"\buntil (\d{4})\b")

# label -> pattern. The flag recorded is the verbatim match.
_NOTES = [
    ("ECC", re.compile(r"\bwith ECC\b|\bECC\b")),
    ("dGPU", re.compile(r"\b(?:with|without|no) dGPU(?: support)?\b", re.IGNORECASE)),
    ("functional safety", re.compile(r"\b(?:optional )?functional\s+safety\b", re.IGNORECASE)),
    ("safety MCU", re.compile(r"\bsafety MCU\b", re.IGNORECASE)),
    ("pin-compatible", re.compile(r"\b[Pp]in-compatible(?: with [A-Z][\w ]*?(?=[.;,]|$))?")),
    ("MIG", re.compile(r"\bMIG-capable\b")),
    ("ConnectX-7", re.compile(r"\b(?:dual )?\d+Gb/s ConnectX-7\b|\bConnectX-7\b")),
    ("QSFP28", re.compile(r"\bQSFP28\b[\w ]*?(?=,|$)")),
    ("Wi-Fi 6E", re.compile(r"\bWi-Fi 6E\b")),
    ("PCIe Gen", re.compile(r"\bPCIe Gen\d\b")),
    ("lifecycle", re.compile(r"\b\d+-year lifecycle(?: \(until \d{4}\))?")),
]


def extract_summary_facts(summary: str) -> dict[str, object]:
    """Return {summary_column: value}. Missing facts are simply absent."""
    s = norm_text(summary)
    out: dict[str, object] = {}
    if not s:
        return out
    m = _PRICE.search(s)
    if m:
        out["summary__price_usd"] = clean_num(to_number(m.group(1)))
    pns = list(dict.fromkeys(_PN.findall(s)))
    if pns:
        out["summary__part_numbers"] = "; ".join(pns)
    cpus = list(dict.fromkeys(_CPU.findall(s)))
    if cpus:
        out["summary__cpu_model"] = "; ".join(cpus)
    fp16 = list(dict.fromkeys(norm_text(x) for x in _FP16.findall(s)))
    if fp16:
        out["summary__fp16_perf"] = "; ".join(fp16)
    m = _POWER_NOTE.search(s)
    if m:
        out["summary__power_note"] = norm_text(m.group(0))
    m = _UNTIL.search(s)
    if m:
        out["summary__lifecycle_until"] = int(m.group(1))
    notes = []
    for _label, pat in _NOTES:
        for mm in pat.finditer(s):
            t = norm_text(mm.group(0))
            if t and t not in notes and not any(t in n for n in notes):
                notes.append(t)
    if notes:
        out["summary__notes_flags"] = "; ".join(notes)
    return out


# --------------------------------------------------------------------------- #
# Numbers in the summary, for the summary-vs-table cross-check in qa.py.
# (kind, regex, table columns it should match)
# --------------------------------------------------------------------------- #
_N = r"(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)"
CROSS_CHECKS = [
    ("INT8 TOPS", re.compile(rf"{_N}\s*(?:INT8\s+)?TOPS\b"), ["ai_perf_tops", "ai_perf_tops_super"]),
    ("FP4 TFLOPS", re.compile(rf"{_N}\s*FP4\s+TFLOPS\b"), ["fp4_tflops"]),
    ("memory GB", re.compile(rf"(?<![\d.,]){_N}\s?GB\b(?!/s)"), ["memory_gb", "onboard_storage_gb"]),
    ("bandwidth GB/s", re.compile(rf"{_N}\s?GB/s"), ["memory_bw_gbps", "memory_bw_gbps_super"]),
    ("CUDA cores", re.compile(rf"{_N}\s*(?:CUDA\b|-core [\w-]+ GPU)"), ["gpu_cuda_cores"]),
    ("Tensor cores", re.compile(rf"{_N}\s*Tensor\b"), ["tensor_cores"]),
    # single W figure, not the upper end of a range (those are checked below)
    ("power W", re.compile(rf"(?<![\d.,–-]){_N}\s?W\b"),
     ["power_min_w", "power_max_w", "power_super_min_w", "power_super_max_w",
      "max_power_consumption_w", "poe_budget_w"]),
    ("power range W", re.compile(rf"{_N}\s*[–-]\s*{_N}\s?W\b"),
     ["power_min_w", "power_max_w", "power_super_min_w", "power_super_max_w"]),
]


def summary_numbers(summary: str):
    """Yield (kind, matched_text, [numbers], columns)."""
    s = norm_text(summary)
    for kind, pat, cols in CROSS_CHECKS:
        for m in pat.finditer(s):
            nums = [to_number(g) for g in m.groups()]
            yield kind, m.group(0), nums, cols
