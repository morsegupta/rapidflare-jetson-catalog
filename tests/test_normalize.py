"""Unit tests for every edge case in the brief (numbered as in the brief).
Cases that need the whole pipeline (2, 17, 19 with real PDFs) are also covered
in test_extract.py / test_golden.py."""
from __future__ import annotations

import pytest

from src.catalog import build_catalog
from src.extract import FileExtraction, RawRow, product_id_from_filename, rows_from_layout_text, rows_from_words
from src.normalize import (norm_text, parse_attribute, parse_bool, parse_dims, parse_ethernet_gbps, parse_number,
                           parse_range, to_number)
from src.qa import run_all
from src.summary import extract_summary_facts


def _fx(rows, file="NVIDIA_Test_Module_datasheet.pdf", title="Test Module", summary=""):
    fx = FileExtraction(file=file, product_id=product_id_from_filename(file), title=title,
                        title_source="font", summary=summary, summary_page=1 if summary else None)
    fx.rows = [RawRow(st, a, v, page=pg, method="table") for st, a, v, pg in rows]
    return fx


def _build(rows, **kw):
    cat = build_catalog([_fx(rows, **kw)])
    return cat, cat.products[0], cat.sources[0]


# 1. Multi-line cells are rejoined with one space ---------------------------- #
@pytest.mark.parametrize("raw,expected", [
    ("Max AI Performance, Super mode\n(TOPS)", "Max AI Performance, Super mode (TOPS)"),
    ("1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1\nhr/axis", "1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1 hr/axis"),
    ("CE, FCC Class A, EN 55032, EN 55035,\nMIL-STD-810G", "CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G"),
    ("Depends on power mode, Depends on installed\nperipherals", "Depends on power mode, Depends on installed peripherals"),
])
def test_01_multiline_cells(raw, expected):
    assert norm_text(raw) == expected
    assert "\n" not in norm_text(raw)


# 2. Tables split across pages, header repeated (strategy B and C, synthetic) #
def _w(text, x0, top, size=9.5):
    return {"text": text, "x0": x0, "top": top, "size": size}


def test_02_split_table_words_and_continuation():
    hdr = [_w("Spec", 57, 100), _w("type", 82, 100), _w("Attribute", 148, 100), _w("Value", 335, 100)]
    words = hdr + [
        _w("Thermal", 57, 120), _w("Operating", 148, 120), _w("Temp", 190, 120), _w("Depends", 335, 120),
        _w("on", 370, 120), _w("installed", 385, 120),
        _w("peripherals", 335, 132),                                     # continuation line
        _w("Page", 519, 800, size=8), _w("1", 540, 800, size=8),         # footer, ignored
    ]
    rows, bounds = rows_from_words(words, 1)
    assert [(r.spec_type, r.attribute, r.value) for r in rows] == [
        ("Thermal", "Operating Temp", "Depends on installed peripherals")]
    # page 2 repeats the header: it is dropped, page number is real
    rows2, _ = rows_from_words(hdr + [_w("Mechanical", 57, 120), _w("Weight", 148, 120), _w("2,700", 335, 120),
                                      _w("g", 360, 120)], 2, bounds)
    assert [(r.spec_type, r.attribute, r.value, r.page) for r in rows2] == [("Mechanical", "Weight", "2,700 g", 2)]


def test_02_split_table_layout_text():
    def line(a="", b="", c=""):
        return a.ljust(23) + b.ljust(40) + c

    text = "\n".join([
        line("Spec type", "Attribute", "Value"), "",
        line("Compliance", "Certifications", "CE, FCC Class A,"),
        line("", "", "MIL-STD-810G"),
        line("Performance", "Max AI Performance, Super mode", "117 TOPS"),
        line("", "(TOPS)"),
        " " * 80 + "Page 2",
    ])
    rows, _ = rows_from_layout_text(text, 2)
    assert [(r.spec_type, r.attribute, r.value) for r in rows] == [
        ("Compliance", "Certifications", "CE, FCC Class A, MIL-STD-810G"),
        ("Performance", "Max AI Performance, Super mode (TOPS)", "117 TOPS")]


# 3. Whitespace + unicode ---------------------------------------------------- #
def test_03_whitespace_and_nfc():
    assert norm_text(" Blox - MX1010-1") == "Blox - MX1010-1"
    assert norm_text("a  \t b  ") == "a b"
    assert norm_text("°C") == "°C" and norm_text("Cé") == "Cé"


# 4. Thousands separators ---------------------------------------------------- #
@pytest.mark.parametrize("raw,num", [("1,792", 1792), ("2,070", 2070), ("1,035", 1035), ("2,700 g", 2700)])
def test_04_thousands(raw, num):
    assert parse_number(raw)[0] == num


def test_04_comma_lists_untouched():
    assert parse_number("CE, FCC, KC") is None
    assert to_number("1,79") is None


# 5. Ranges ------------------------------------------------------------------ #
@pytest.mark.parametrize("raw,lo,hi,unit", [
    ("15–40 W", 15, 40, "W"), ("7.5–15 W", 7.5, 15, "W"), ("12–24 V", 12, 24, "V"), ("8–35 V", 8, 35, "V"),
    ("12-24 V", 12, 24, "V"), ("5 ~ 10 W", 5, 10, "W"), ("10 to 20 W", 10, 20, "W"), ("-25 to 80", -25, 80, None),
    ("-25 °C to 80 °C", -25, 80, "°C"),
])
def test_05_ranges(raw, lo, hi, unit):
    assert parse_range(raw) == (lo, hi, unit)


# 6. Negative single value is not a range ------------------------------------ #
def test_06_negative_single():
    assert parse_range("-25 °C") is None
    assert parse_number("-25 °C") == (-25, "°C")


# 7. Units in value, in attribute, or both ----------------------------------- #
def test_07_units():
    assert parse_number("0.236 TFLOPS") == (0.236, "TFLOPS")
    assert parse_number("273") == (273, None)
    assert parse_attribute("Memory Bandwidth (GB/s)")[2] == "GB/s"
    assert parse_attribute("PoE Total Power Budget (W)")[2] == "W"
    assert parse_attribute("Digital I/O Channels (Total)")[2] is None
    _, p, _ = _build([("Memory", "Memory Bandwidth (GB/s)", "273", 1),
                      ("Power", "PoE Total Power Budget (W)", "30 W", 1)])
    assert p["memory_bw_gbps"] == 273 and p["poe_budget_w"] == 30
    # a unit that contradicts the schema is not parsed, raw text kept
    cat, p, _ = _build([("Memory", "Memory", "1 TB", 1)])
    assert p["memory_gb"] is None and p["other__memory"] == "1 TB"
    assert any(f["check"] == "unit_mismatch" for f in cat.flags)


# 8. Super mode twins -------------------------------------------------------- #
def test_08_super_mode():
    assert parse_attribute("Max AI Performance, Super mode\n(TOPS)") == ("Max AI Performance (TOPS)", "super", "TOPS")
    assert parse_attribute("Power Envelope, Super mode") == ("Power Envelope", "super", None)
    _, p, _ = _build([
        ("Power", "Power Envelope", "7–15 W", 1), ("Power", "Power Envelope, Super mode", "7–25 W", 1),
        ("Memory", "Memory Bandwidth (GB/s)", "68", 1), ("Memory", "Memory Bandwidth, Super mode (GB/s)", "102", 1),
        ("Performance", "Max AI Performance (TOPS)", "40 TOPS", 1),
        ("Performance", "Max AI Performance, Super mode\n(TOPS)", "67 TOPS", 1),
        ("Performance", "Max FP32 TFLOPS, Super mode", "2.1 TFLOPS", 1)])
    assert (p["power_min_w"], p["power_max_w"], p["power_super_min_w"], p["power_super_max_w"]) == (7, 15, 7, 25)
    assert (p["memory_bw_gbps"], p["memory_bw_gbps_super"]) == (68, 102)
    assert (p["ai_perf_tops"], p["ai_perf_tops_super"]) == (40, 67)
    assert p["fp32_tflops"] is None and p["fp32_tflops_super"] == 2.1


# 9. Real zero vs not stated ------------------------------------------------- #
def test_09_zero_vs_blank():
    _, p, _ = _build([("Compute", "Tensor Cores", "0", 1), ("Compute", "NVDLA Engines", "0", 1)])
    assert p["tensor_cores"] == 0 and p["nvdla_engines"] == 0
    assert p["ai_perf_tops"] is None          # no row -> blank, never 0


# 10. Booleans --------------------------------------------------------------- #
def test_10_booleans():
    assert parse_bool("Yes") is True and parse_bool("No") is False and parse_bool("maybe") is None
    _, p, _ = _build([("I/O", "HDMI", "Yes", 1)])
    assert p["has_hdmi"] is True
    assert p["has_displayport"] is None       # missing -> blank, not FALSE


# 11. AI performance bases stay separate ------------------------------------- #
def test_11_ai_perf_bases():
    _, p, _ = _build([("Performance", "Max AI Performance (TOPS)", "1,035 TOPS", 1),
                      ("Performance", "Max FP4 AI Performance (TFLOPS)", "2,070 TFLOPS", 1),
                      ("Performance", "Max FP32 TFLOPS", "8.064 TFLOPS", 1),
                      ("Performance", "AI Performance Basis", "INT8 TOPS (dense)", 1)])
    assert (p["ai_perf_tops"], p["fp4_tflops"], p["fp32_tflops"]) == (1035, 2070, 8.064)
    assert p["ai_perf_basis"] == "INT8 TOPS (dense)"


# 12. Temperatures stay separate --------------------------------------------- #
def test_12_temperatures():
    _, p, _ = _build([("Thermal", "Module Max TTP Temperature", "80 °C", 1),
                      ("Thermal", "Module Max Junction Temperature", "115 °C", 1),
                      ("Thermal", "Min Operating Temp (device)", "-25 °C", 1),
                      ("Thermal", "Max Operating Temp (device)", "80 °C", 1),
                      ("Thermal", "Operating Temp Condition", "Requires airflow", 1)])
    assert (p["module_max_ttp_c"], p["module_max_junction_c"], p["op_temp_min_c"], p["op_temp_max_c"]) == (80, 115, -25, 80)
    assert p["op_temp_condition"] == "Requires airflow"


# 13. Power concepts stay separate ------------------------------------------- #
def test_13_power_concepts():
    _, p, _ = _build([("Power", "Power Envelope", "15–40 W", 1), ("Power", "Max Power Consumption", "78 W", 1),
                      ("Power", "Power Input", "12–24 V", 1), ("Power", "PoE Total Power Budget (W)", "30 W", 1)])
    assert (p["power_min_w"], p["power_max_w"], p["max_power_consumption_w"]) == (15, 40, 78)
    assert (p["power_input_min_v"], p["power_input_max_v"], p["poe_budget_w"]) == (12, 24, 30)


# 14. Dimensions ------------------------------------------------------------- #
def test_14_dimensions():
    assert parse_dims("243.19 × 112.4 × 56.88 mm") == ([243.19, 112.4, 56.88], "mm")
    _, p, _ = _build([("Mechanical", "Dimensions", "115 × 41 × 227.2 mm", 1)])
    assert p["dimensions_raw"] == "115 × 41 × 227.2 mm"
    assert (p["dim_1_mm"], p["dim_2_mm"], p["dim_3_mm"]) == (115, 41, 227.2)


# 15. Free text verbatim; numbers only for whitelisted attributes ------------ #
def test_15_free_text_verbatim():
    vib = "1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1\nhr/axis"
    cat, p, _ = _build([("Mechanical", "Vibration Rating", vib, 1), ("Thermal", "Cooling", "Fan/Fanless", 1),
                        ("Mechanical", "Mounting Type", "Desktop, DIN rail, Wall mount, VESA", 1),
                        ("I/O", "M.2 Slots (Key / Size)", "B-key 3052, E-key 2230, M-key 2280", 1)])
    assert p["vibration_rating"] == norm_text(vib)
    assert p["cooling"] == "Fan/Fanless"
    long = [r for r in cat.specs_long if r["attribute_raw"] == "Vibration Rating"][0]
    assert long["value_min"] is None and long["value_max"] is None and long["value_num"] is None


# 16. Ethernet speed --------------------------------------------------------- #
def test_16_ethernet():
    assert parse_ethernet_gbps("1GbE") == 1 and parse_ethernet_gbps("25GbE") == 25
    assert parse_ethernet_gbps("100Mbps") == 0.1
    _, p, _ = _build([("I/O", "Max Ethernet Speed", "25GbE", 1)])
    assert p["max_ethernet_raw"] == "25GbE" and p["max_ethernet_gbps"] == 25


# 17. Title vs filename ------------------------------------------------------ #
def test_17_title_vs_filename():
    assert product_id_from_filename("AI_Blox_Blox_MX1010_1_datasheet.pdf") == "ai-blox-blox-mx1010-1"
    _, p, s = _build([("Identity", "Manufacturer", "AI Blox", 1)], file="AI_Blox_Blox_MX1010_1_datasheet.pdf",
                     title="Blox - MX1010-1")
    assert p["product_name"] == "Blox - MX1010-1" and "title" in s["product_name"]
    _, p, s = _build([("Identity", "Manufacturer", "X", 1)], file="X_Box_datasheet.pdf", title="")
    assert p["product_name"] == "X Box" and s["product_name"].startswith("derived")


# 18. Unknown attributes are kept --------------------------------------------- #
def test_18_unknown_attribute_kept():
    cat, p, s = _build([("I/O", "Thunderbolt Ports", "2", 1), ("Sensors", "IMU", "Yes", 1)])
    assert p["other__thunderbolt_ports"] == "2" and p["other__imu"] == "Yes"
    assert s["other__thunderbolt_ports"].endswith("| p.1 | table")
    checks = {f["check"] for f in cat.flags}
    assert "unmapped_attribute" in checks and "unknown_spec_type" in checks
    assert len(cat.specs_long) == 2


# 19. Summary-only facts ----------------------------------------------------- #
def test_19_summary_facts():
    f = extract_summary_facts(
        "IGX Thor system-on-module (P/N 900-23834-0080-000) ... Jetson T5000 (P/N 900-13834-0080-001) "
        "but form-factor and pin-compatible with it. 14-core Neoverse-V3AE.")
    assert f["summary__part_numbers"] == "900-23834-0080-000; 900-13834-0080-001"
    assert f["summary__cpu_model"] == "Neoverse-V3AE"
    assert extract_summary_facts("Compact dev kit (67 TOPS Super mode), $249; reference")["summary__price_usd"] == 249
    f = extract_summary_facts("up to 1705 TOPS, 64GB LPDDR5 with ECC, up to 125 W without dGPU, "
                              "10-year lifecycle (until 2033).")
    assert f["summary__power_note"] == "up to 125 W without dGPU" and f["summary__lifecycle_until"] == 2033
    assert "with ECC" in f["summary__notes_flags"]
    assert extract_summary_facts("Pascal SoM; 1.33 TFLOPS FP16, dual-Denver + 4-core Cortex-A57")[
        "summary__cpu_model"] == "Denver; Cortex-A57"
    # a summary value never overwrites a table value
    cat, p, s = _build([("Performance", "Max AI Performance (TOPS)", "40 TOPS", 1)],
                       summary="Compact dev kit (67 TOPS Super mode), $249.")
    assert p["ai_perf_tops"] == 40 and s["ai_perf_tops"].endswith("table")
    assert any(r["extraction_method"] == "summary_regex" for r in cat.specs_long)


# 20. Derived values say they are derived ------------------------------------ #
def test_20_derived():
    _, p, s = _build([("Identity", "Device Type", "System-on-Module", 1),
                      ("Compatibility", "Compute Platforms", "NVIDIA Jetson", 1)])
    assert (p["manufacturer"], s["manufacturer"]) == ("NVIDIA", "derived: filename prefix")
    assert (p["category"], s["category"]) == ("System-on-Module", "derived: Device Type")
    assert (p["platform"], s["platform"]) == ("Jetson", "derived: Compute Platforms")
    _, p, s = _build([("Identity", "Manufacturer", "Vecow", 1)], file="Vecow_EAC_2100_datasheet.pdf")
    assert p["category"] == "Partner System" and s["category"].startswith("derived")


# Sanity checks: duplicates kept + flagged; incomplete rows flagged ---------- #
def test_duplicates_and_incomplete_rows():
    cat, p, _ = _build([("Compute", "CPU Cores", "8", 1), ("Compute", "CPU Cores", "12", 2),
                        ("Compute", "GPU Architecture", "", 1)])
    assert p["cpu_cores"] == 8
    assert len([r for r in cat.specs_long if r["attribute_raw"] == "CPU Cores"]) == 2
    checks = [f["check"] for f in cat.flags]
    assert "duplicate_attribute" in checks and "incomplete_row" in checks


def test_qa_never_changes_data():
    cat, p, _ = _build([("Mechanical", "Shock Rating", "EN 60068", 1), ("Mechanical", "Vibration Rating", "EN 60068", 1),
                        ("Power", "Power Envelope", "40–10 W", 1)])
    flags = run_all(cat, [])
    checks = {f["check"] for f in flags}
    assert {"shock_equals_vibration", "range_min_gt_max"} <= checks
    assert p["power_min_w"] == 40 and p["power_max_w"] == 10
