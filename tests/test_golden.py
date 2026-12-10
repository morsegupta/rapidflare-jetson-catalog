"""Hand-verified golden values (value + source page) and catalog-level invariants.
Runs against a fresh build when PDFs are present, else the committed xlsx."""
from __future__ import annotations

import pytest

AGX64 = "nvidia-jetson-agx-orin-64gb"
AGX32 = "nvidia-jetson-agx-orin-32gb"
NANO8 = "nvidia-jetson-orin-nano-8gb"
THOR = "nvidia-jetson-agx-thor-t5000"
NANO = "nvidia-jetson-nano"
TX2 = "nvidia-jetson-tx2"
AETINA = "aetina-aib-mn33-s1"
NEOUSYS = "neousys-nru-120s"
BLOX = "ai-blox-blox-mx1010-1"
VECOW = "vecow-eac-2100"
SEEED = "seeed-studio-recomputer-industrial-j2012"
IGXDK = "nvidia-igx-thor-developer-kit-mini"
DK = "nvidia-jetson-orin-nano-super-developer-kit"
IGXT5 = "nvidia-igx-t5000"

GOLDEN = [
    (AGX64, "gpu_cuda_cores", 2048, 1),
    (AGX64, "power_min_w", 15, 1), (AGX64, "power_max_w", 60, 1),
    (AGX64, "ai_perf_tops", 275, 1),
    (AGX32, "ai_perf_tops", 200, 1), (AGX32, "ai_perf_tops_super", 241, 1),
    (AGX32, "power_super_max_w", 60, 1),
    (AGX32, "ai_perf_basis", "INT8 TOPS (sparse, Base)", 1),
    (NANO8, "power_min_w", 7, 1), (NANO8, "power_max_w", 15, 1),
    (NANO8, "power_super_min_w", 7, 1), (NANO8, "power_super_max_w", 25, 1),
    (NANO8, "memory_bw_gbps", 68, 1), (NANO8, "memory_bw_gbps_super", 102, 1),
    (NANO8, "nvdla_engines", 0, 1),
    (THOR, "ai_perf_tops", 1035, 1), (THOR, "fp4_tflops", 2070, 1), (THOR, "fp32_tflops", 8.064, 1),
    (THOR, "module_max_junction_c", 115, 1),
    (NANO, "tensor_cores", 0, 1),
    (TX2, "power_min_w", 7.5, 1), (TX2, "lifecycle_status", "EOL", 1),
    (AETINA, "ai_perf_tops_super", 117, 2),
    (AETINA, "vibration_rating", "1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1 hr/axis", 2),
    (AETINA, "op_temp_min_c", -25, 1), (AETINA, "op_temp_max_c", 80, 1),
    (AETINA, "usb_ports", 4, 1), (AETINA, "ethernet_ports", 3, 1),
    (NEOUSYS, "certifications", "CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G", 2),
    (NEOUSYS, "weight_g", 2700, 2),
    (NEOUSYS, "power_input_min_v", 8, 1), (NEOUSYS, "power_input_max_v", 35, 1),
    (NEOUSYS, "op_temp_condition", "Depends on power mode, Depends on installed peripherals", 1),
    (NEOUSYS, "compute_modules", "Jetson AGX Xavier 32GB", 2),
    (BLOX, "product_name", "Blox - MX1010-1", 1),
    (BLOX, "dim_1_mm", 115, 1), (BLOX, "dim_2_mm", 41, 1), (BLOX, "dim_3_mm", 227.2, 1),
    (BLOX, "compute_module_families", "Jetson Nano", 2),
    (VECOW, "m2_slots_keys", "B-key 3052, E-key 2230, M-key 2280", 1),
    (VECOW, "power_input_min_v", 9, 1), (VECOW, "power_input_max_v", 50, 1),
    (SEEED, "mounting_type", "Desktop, DIN rail, Wall mount, VESA", 2),
    (IGXDK, "dim_1_mm", 243.19, 1), (IGXDK, "dim_2_mm", 112.4, 1), (IGXDK, "dim_3_mm", 56.88, 1),
    (IGXDK, "max_ethernet_gbps", 25, 1),
    (DK, "summary__price_usd", 249, 1),
]


def _page(src: str) -> int:
    return int(src.split("| p.")[1].split("|")[0])


@pytest.mark.parametrize("pid,col,expected,page", GOLDEN, ids=[f"{g[0]}.{g[1]}" for g in GOLDEN])
def test_golden(products, sources, pid, col, expected, page):
    got = products[pid][col]
    if isinstance(expected, float):
        assert got == pytest.approx(expected)
    else:
        assert got == expected
        assert type(got) is type(expected), f"{col} stored as {type(got).__name__}"
    assert _page(sources[pid][col]) == page


def test_golden_summary_sources(sources):
    assert sources[DK]["summary__price_usd"].endswith("summary_regex")


def test_igx_t5000_part_numbers(products, sources):
    assert "900-23834-0080-000" in products[IGXT5]["summary__part_numbers"]
    assert _page(sources[IGXT5]["summary__part_numbers"]) == 1


def test_nano_tops_blank(products, sources):
    assert products[NANO]["ai_perf_tops"] is None
    assert sources[NANO]["ai_perf_tops"] is None


def test_counts(wb, products):
    table_rows = [r for r in wb["Specs_Long"] if r["extraction_method"] != "summary_regex"]
    assert len(table_rows) == 466
    assert len(products) == 20
    assert len({(r["spec_type"], r["attribute_raw"]) for r in table_rows}) == 77


def test_every_value_has_a_source(wb):
    cols = list(wb["Products"][0].keys())
    for p, s in zip(wb["Products"], wb["Products_Sources"]):
        assert p["product_id"] == s["product_id"]
        for c in cols:
            if p[c] is not None and p[c] != "":
                assert s[c], f"{p['product_id']}.{c} has no source"


def test_sheet_order(wb):
    assert wb["_names"] == ["README", "Products", "Products_Sources", "Modules_View", "Systems_View",
                            "Specs_Long", "Compatibility", "QA_Flags", "Run_Log"]


def test_no_unmapped_or_errors_on_known_data(wb):
    checks = {f["check"] for f in wb["QA_Flags"]}
    assert "unmapped_attribute" not in checks
    assert not [f for f in wb["QA_Flags"] if f["severity"] == "error"]


def test_expected_qa_findings(wb):
    got = {(f["product_id"], f["check"]) for f in wb["QA_Flags"]}
    for item in [(BLOX, "shock_equals_vibration"), (SEEED, "fanless_needs_airflow"),
                 (DK, "kit_form_factor_is_module"), (IGXDK, "kit_form_factor_is_module"),
                 (TX2, "lifecycle_eol"), (NEOUSYS, "lifecycle_eol"), (SEEED, "lifecycle_eol"),
                 ("nvidia-igx-orin-700", "no_power_in_table"), ("nvidia-igx-orin-700", "summary_only_fact"),
                 ("nvidia-jetson-orin-nx-16gb", "summary_uses_super_mode"), (AETINA, "summary_uses_super_mode")]:
        assert item in got, item
    assert not [f for f in wb["QA_Flags"] if f["check"] == "summary_table_mismatch"]


def test_views(wb):
    assert {p["category"] for p in wb["Modules_View"]} == {"System-on-Module"}
    assert "System-on-Module" not in {p["category"] for p in wb["Systems_View"]}
    assert len(wb["Modules_View"]) + len(wb["Systems_View"]) == 20


def test_compatibility_orin_nx(wb):
    rows = [r for r in wb["Compatibility"] if r["compatible_with"] == "Jetson Orin NX"]
    assert AETINA in {r["product_id"] for r in rows}
    assert all("Jetson Orin NX 16GB" in (r["catalog_modules_in_same_family"] or "") for r in rows)


def _compat(wb, pid, rel):
    return [r for r in wb["Compatibility"] if r["product_id"] == pid and r["relation"] == rel]


def test_compatibility_match_note_aetina(wb):
    (mod,) = _compat(wb, AETINA, "module")
    assert mod["compatible_with"] == "Jetson Orin NX 8GB"
    assert mod["module_in_catalog"] is False
    assert mod["match_note"] == "Jetson Orin NX 8GB: no datasheet in catalog; the 16GB variant is a different SKU"
    (fam,) = _compat(wb, AETINA, "module_family")
    assert fam["catalog_modules_in_same_family"] == "Jetson Orin NX 16GB"
    assert fam["match_note"] == ("Family match only. The system's memory (8 GB) suggests a different "
                                 "variant than the catalog module(s)")


def test_compatibility_match_note_vecow(wb):
    assert _compat(wb, VECOW, "module") == []          # Vecow lists no specific module
    (fam,) = _compat(wb, VECOW, "module_family")
    assert fam["compatible_with"] == "Jetson Xavier NX"
    assert fam["catalog_modules_in_same_family"] == "Jetson Xavier NX 16GB"
    assert fam["match_note"] == ("Family match only. The system's memory (8 GB) suggests a different "
                                 "variant than the catalog module(s)")


def test_compatibility_no_note_when_memory_matches(wb):
    for pid in (NEOUSYS, SEEED):
        (fam,) = _compat(wb, pid, "module_family")
        assert fam["match_note"] is None
        (mod,) = _compat(wb, pid, "module")
        assert mod["module_in_catalog"] is True and mod["match_note"].endswith(": datasheet in catalog")


def test_family_memory_mismatch_flags(wb):
    flagged = {f["product_id"] for f in wb["QA_Flags"] if f["check"] == "family_memory_mismatch"}
    assert flagged == {AETINA, VECOW}
    assert all(f["severity"] == "info" for f in wb["QA_Flags"] if f["check"] == "family_memory_mismatch")


def test_run_log(wb):
    assert len(wb["Run_Log"]) == 20
    assert all(r["status"] == "OK" and r["rows_extracted"] == r["expected_rows"] for r in wb["Run_Log"])
