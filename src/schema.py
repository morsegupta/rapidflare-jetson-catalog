"""Single source of truth for how raw datasheet rows map to catalog columns.

SCHEMA maps (spec_type, attribute_base) -> a field spec:
    col    : canonical column (for range/dims/ethernet: see the extra keys)
    type   : int | float | range | bool | text | dims | ethernet
    unit   : expected unit (numbers are only parsed for numeric types)
    super  : True if a ", Super mode" twin exists -> <col>_super columns
    desc   : one-line description for the README sheet

Only types int/float/range/dims/ethernet are parsed as numbers (the numeric
whitelist). Everything else is kept verbatim, so e.g. '5 ~ 500 Hz' inside a
vibration rating is never read as a range.
"""
from __future__ import annotations

from .normalize import norm_key

PIPELINE_VERSION = "1.0.0"

SPEC_TYPES = {
    "Power", "Memory", "Compute", "Thermal", "Identity", "Mechanical",
    "Performance", "Compatibility", "I/O", "Storage", "Software", "Ecosystem",
    "Compliance", "Connectivity", "Application", "Environmental",
}

NUMERIC_TYPES = {"int", "float", "range", "dims", "ethernet"}


def _f(col, type_, unit=None, desc="", **extra):
    d = {"col": col, "type": type_, "unit": unit, "desc": desc}
    d.update(extra)
    return d


SCHEMA: dict[tuple[str, str], dict] = {
    # Identity
    ("Identity", "Device Type"): _f("device_type_raw", "text", desc="Device Type as printed (NVIDIA products only)"),
    ("Identity", "Manufacturer"): _f("manufacturer", "text", desc="Manufacturer (table row; partner systems only)"),
    ("Identity", "Product Line"): _f("product_line", "text", desc="Product line / series"),
    ("Identity", "Lifecycle Status"): _f("lifecycle_status", "text", desc="Lifecycle status, e.g. Active / EOL"),
    # Compute
    ("Compute", "GPU Architecture"): _f("gpu_architecture", "text", desc="GPU architecture"),
    ("Compute", "GPU CUDA Cores"): _f("gpu_cuda_cores", "int", desc="GPU CUDA cores"),
    ("Compute", "Tensor Cores"): _f("tensor_cores", "int", desc="Tensor cores (0 is a real stated zero)"),
    ("Compute", "NVDLA Engines"): _f("nvdla_engines", "int", desc="NVDLA engines (0 is a real stated zero)"),
    ("Compute", "CPU Cores"): _f("cpu_cores", "int", desc="CPU cores"),
    # Performance (three different bases, never merged)
    ("Performance", "Max AI Performance (TOPS)"): _f("ai_perf_tops", "float", "TOPS", super=True,
                                                    desc="Max AI performance, INT8 TOPS (basis in ai_perf_basis when stated)"),
    ("Performance", "AI Performance Basis"): _f("ai_perf_basis", "text", desc="Basis of the TOPS figure, e.g. INT8 sparse/dense"),
    ("Performance", "Max FP4 AI Performance (TFLOPS)"): _f("fp4_tflops", "float", "TFLOPS", desc="Max FP4 AI performance, TFLOPS"),
    ("Performance", "Max FP32 TFLOPS"): _f("fp32_tflops", "float", "TFLOPS", super=True, desc="Max FP32 performance, TFLOPS"),
    # Memory
    ("Memory", "Memory"): _f("memory_gb", "float", "GB", desc="Memory size"),
    ("Memory", "Memory Type"): _f("memory_type", "text", desc="Memory type"),
    ("Memory", "Memory Bandwidth (GB/s)"): _f("memory_bw_gbps", "float", "GB/s", super=True, desc="Memory bandwidth"),
    # Power (four different concepts, never merged)
    ("Power", "Power Envelope"): _f("power", "range", "W", super=True,
                                    cols=("power_min_w", "power_max_w"),
                                    super_cols=("power_super_min_w", "power_super_max_w"),
                                    desc="Module power envelope (configurable power modes)"),
    ("Power", "Max Power Consumption"): _f("max_power_consumption_w", "float", "W", desc="System max power consumption"),
    ("Power", "Power Input"): _f("power_input", "range", "V", cols=("power_input_min_v", "power_input_max_v"),
                                 desc="DC input voltage range"),
    ("Power", "PoE Standard"): _f("poe_standard", "text", desc="PoE standard"),
    ("Power", "PoE Total Power Budget (W)"): _f("poe_budget_w", "float", "W", desc="Total PoE power budget"),
    # Thermal (four different temperatures, never merged)
    ("Thermal", "Module Max TTP Temperature"): _f("module_max_ttp_c", "float", "°C", desc="Module max thermal transfer plate temperature"),
    ("Thermal", "Module Max Junction Temperature"): _f("module_max_junction_c", "float", "°C", desc="Module max junction temperature"),
    ("Thermal", "Min Operating Temp (device)"): _f("op_temp_min_c", "float", "°C", desc="Device min operating temperature"),
    ("Thermal", "Max Operating Temp (device)"): _f("op_temp_max_c", "float", "°C", desc="Device max operating temperature"),
    ("Thermal", "Operating Temp Condition"): _f("op_temp_condition", "text", desc="Conditions on the operating temperature (verbatim)"),
    ("Thermal", "Cooling"): _f("cooling", "text", desc="Cooling, e.g. Fanless"),
    # Mechanical
    ("Mechanical", "Form Factor"): _f("form_factor", "text", desc="Form factor / module connector"),
    ("Mechanical", "Dimensions"): _f("dimensions", "dims", "mm",
                                     cols=("dimensions_raw", "dim_1_mm", "dim_2_mm", "dim_3_mm"),
                                     desc="Dimensions in the order printed (not labelled L/W/H by the datasheet)"),
    ("Mechanical", "Weight"): _f("weight_g", "float", "g", desc="Weight"),
    ("Mechanical", "IP Rating"): _f("ip_rating", "text", desc="Ingress protection rating"),
    ("Mechanical", "Mounting Type"): _f("mounting_type", "text", desc="Mounting options (verbatim list)"),
    ("Mechanical", "Shock Rating"): _f("shock_rating", "text", desc="Shock rating (verbatim)"),
    ("Mechanical", "Vibration Rating"): _f("vibration_rating", "text", desc="Vibration rating (verbatim)"),
    ("Environmental", "Humidity Rating"): _f("humidity_rating", "text", desc="Humidity rating (verbatim)"),
    # I/O counts
    ("I/O", "Ethernet Ports"): _f("ethernet_ports", "int", desc="Ethernet ports"),
    ("I/O", "Max Ethernet Speed"): _f("max_ethernet", "ethernet", "Gbps", cols=("max_ethernet_raw", "max_ethernet_gbps"),
                                      desc="Fastest Ethernet port"),
    ("I/O", "PoE Port Count"): _f("poe_ports", "int", desc="PoE ports"),
    ("I/O", "USB Ports"): _f("usb_ports", "int", desc="USB ports"),
    ("I/O", "M.2 Slot Count"): _f("m2_slot_count", "int", desc="M.2 slots"),
    ("I/O", "M.2 Slots (Key / Size)"): _f("m2_slots_keys", "text", desc="M.2 slot keys / sizes (verbatim)"),
    ("I/O", "Mini-PCIe Slot Count"): _f("mini_pcie_slots", "int", desc="Mini-PCIe slots"),
    ("I/O", "PCIe Max Generation"): _f("pcie_max_gen", "int", desc="Highest PCIe generation"),
    ("I/O", "CAN Port Count"): _f("can_ports", "int", desc="CAN ports"),
    ("I/O", "Serial Port Count"): _f("serial_ports", "int", desc="Serial ports"),
    ("I/O", "Digital I/O Channels (Total)"): _f("dio_total", "int", desc="Digital I/O channels, total"),
    ("I/O", "Digital Input Channels"): _f("di_channels", "int", desc="Digital input channels"),
    ("I/O", "Digital Output Channels"): _f("do_channels", "int", desc="Digital output channels"),
    ("I/O", "MIPI Camera Inputs"): _f("mipi_camera_inputs", "int", desc="MIPI CSI camera inputs"),
    ("I/O", "GMSL Camera Inputs"): _f("gmsl_camera_inputs", "int", desc="GMSL camera inputs"),
    ("I/O", "SFP/QSFP Ports"): _f("sfp_qsfp_ports", "int", desc="SFP/QSFP cages"),
    ("Storage", '2.5" Drive Bays'): _f("drive_bays_2_5in", "int", desc='2.5" drive bays'),
    # I/O booleans (Yes -> TRUE, missing -> blank, never FALSE)
    ("I/O", "HDMI"): _f("has_hdmi", "bool", desc="HDMI output"),
    ("I/O", "DisplayPort"): _f("has_displayport", "bool", desc="DisplayPort output"),
    ("I/O", "PoE"): _f("has_poe", "bool", desc="PoE"),
    ("I/O", "CAN Bus"): _f("has_can", "bool", desc="CAN bus"),
    ("I/O", "M.2 Slot"): _f("has_m2", "bool", desc="M.2 slot"),
    ("I/O", "mPCIe"): _f("has_mpcie", "bool", desc="Mini-PCIe slot"),
    ("I/O", "SIM Slot"): _f("has_sim", "bool", desc="SIM slot"),
    ("I/O", "SD/TF Card"): _f("has_sd_card", "bool", desc="SD/TF card slot"),
    ("I/O", "Digital IO"): _f("has_dio", "bool", desc="Digital I/O"),
    ("I/O", "Serial COM"): _f("has_serial", "bool", desc="Serial COM port"),
    # Storage, connectivity, software
    ("Storage", "Onboard Storage"): _f("onboard_storage_gb", "float", "GB", desc="Onboard storage"),
    ("Connectivity", "WiFi/Bluetooth"): _f("wifi_bt", "bool", desc="Wi-Fi / Bluetooth"),
    ("Connectivity", "Cellular"): _f("cellular", "text", desc="Cellular, e.g. 4G/LTE, 5G"),
    ("Software", "SDK Support"): _f("sdk_support", "text", desc="Supported SDK, e.g. JetPack version"),
    ("Compliance", "Certifications"): _f("certifications", "text", desc="Certifications (verbatim list)"),
    # Compatibility and ecosystem
    ("Compatibility", "Compute Platforms"): _f("compute_platforms", "text", desc="Compute platform, e.g. NVIDIA Jetson"),
    ("Compatibility", "Compute Module Families"): _f("compute_module_families", "text", desc="Compatible module families"),
    ("Compatibility", "Compute Modules"): _f("compute_modules", "text", desc="Specific compatible / shipped module"),
    ("Ecosystem", "Marketplace Listings"): _f("marketplace_listings", "text", desc="Marketplace listings"),
    ("Ecosystem", "Partner Programs"): _f("partner_programs", "text", desc="Partner programs"),
    ("Application", "Application Domains"): _f("application_domains", "text", desc="Application domains"),
}

# Case/whitespace-insensitive lookup tables.
_BY_KEY = {(norm_key(st), norm_key(a)): (st, a) for st, a in SCHEMA}
_BY_ATTR: dict[str, list[tuple[str, str]]] = {}
for _st, _a in SCHEMA:
    _BY_ATTR.setdefault(norm_key(_a), []).append((_st, _a))


def lookup(spec_type: str, attribute_base: str) -> tuple[tuple[str, str] | None, bool]:
    """Return (schema_key, spec_type_matched). Falls back to an attribute-only
    match when the attribute name is unique in the schema (spec_type_matched=False)."""
    k = (norm_key(spec_type), norm_key(attribute_base))
    if k in _BY_KEY:
        return _BY_KEY[k], True
    cands = _BY_ATTR.get(norm_key(attribute_base), [])
    if len(cands) == 1:
        return cands[0], False
    return None, False


def field_columns(f: dict, mode: str = "base") -> list[str]:
    """All Products columns a field writes to."""
    if f["type"] == "range":
        return list(f["super_cols"] if mode == "super" else f["cols"])
    if f["type"] in ("dims", "ethernet"):
        return list(f["cols"])
    return [f["col"] + ("_super" if mode == "super" else "")]


# --------------------------------------------------------------------------- #
# Products column order (wide sheet). Derived / summary columns live here too.
# --------------------------------------------------------------------------- #
PRODUCT_COLUMNS: list[str] = [
    # identity
    "product_id", "product_name", "manufacturer", "category", "platform", "product_line",
    "lifecycle_status", "device_type_raw", "source_file",
    # compute
    "gpu_architecture", "gpu_cuda_cores", "tensor_cores", "nvdla_engines", "cpu_cores", "summary__cpu_model",
    # performance
    "ai_perf_tops", "ai_perf_tops_super", "ai_perf_basis", "fp4_tflops", "fp32_tflops", "fp32_tflops_super",
    "summary__fp16_perf",
    # memory
    "memory_gb", "memory_type", "memory_bw_gbps", "memory_bw_gbps_super",
    # power
    "power_min_w", "power_max_w", "power_super_min_w", "power_super_max_w", "max_power_consumption_w",
    "power_input_min_v", "power_input_max_v", "poe_standard", "poe_budget_w",
    # thermal
    "module_max_ttp_c", "module_max_junction_c", "op_temp_min_c", "op_temp_max_c", "op_temp_condition", "cooling",
    # mechanical
    "form_factor", "dimensions_raw", "dim_1_mm", "dim_2_mm", "dim_3_mm", "weight_g", "ip_rating",
    "mounting_type", "shock_rating", "vibration_rating", "humidity_rating",
    # I/O counts
    "ethernet_ports", "max_ethernet_raw", "max_ethernet_gbps", "poe_ports", "usb_ports", "m2_slot_count",
    "m2_slots_keys", "mini_pcie_slots", "pcie_max_gen", "can_ports", "serial_ports", "dio_total",
    "di_channels", "do_channels", "mipi_camera_inputs", "gmsl_camera_inputs", "sfp_qsfp_ports", "drive_bays_2_5in",
    # I/O booleans
    "has_hdmi", "has_displayport", "has_poe", "has_can", "has_m2", "has_mpcie", "has_sim", "has_sd_card",
    "has_dio", "has_serial",
    # storage, connectivity, software
    "onboard_storage_gb", "wifi_bt", "cellular", "sdk_support", "certifications",
    # compatibility, ecosystem
    "compute_platforms", "compute_module_families", "compute_modules", "marketplace_listings",
    "partner_programs", "application_domains",
    # summary
    "summary_text", "summary__price_usd", "summary__part_numbers", "summary__power_note",
    "summary__lifecycle_until", "summary__notes_flags",
    # other__* columns are inserted here at build time
    "extraction_confidence",
]

# Column metadata for columns not produced from SCHEMA.
DERIVED_COLUMN_INFO = {
    "product_id": ("", "text", "Slug of the datasheet file name"),
    "product_name": ("", "text", "Title of the datasheet (largest bold text on page 1); file name if no title"),
    "category": ("", "text", "System-on-Module / Developer Kit / Board Kit / Partner System (derived)"),
    "platform": ("", "text", "Jetson / IGX (derived from Compute Platforms)"),
    "source_file": ("", "text", "Datasheet file name"),
    "summary_text": ("", "text", "Summary paragraph under the title, verbatim"),
    "summary__cpu_model": ("", "text", "CPU model(s) named in the summary (regex)"),
    "summary__fp16_perf": ("", "text", "FP16 figure from the summary, verbatim (regex)"),
    "summary__price_usd": ("USD", "float", "Price from the summary (regex)"),
    "summary__part_numbers": ("", "text", "NVIDIA part numbers (P/N) from the summary (regex)"),
    "summary__power_note": ("", "text", "Power statement from the summary, verbatim (regex)"),
    "summary__lifecycle_until": ("year", "int", "Lifecycle end year from the summary (regex)"),
    "summary__notes_flags": ("", "text", "Notable features named in the summary: ECC, dGPU, functional safety, ... (regex)"),
    "extraction_confidence": ("", "text", "Worst confidence over the product's table rows: high / medium / low"),
}

CATEGORIES = {"system-on-module": "System-on-Module", "developer kit": "Developer Kit", "board kit": "Board Kit"}

# Known table row counts, used only to report reconciliation in Run_Log and in
# tests. Keyed by file-name prefix (file name minus '_datasheet.pdf').
KNOWN_ROW_COUNTS = {
    "AI_Blox_Blox_MX1010_1": 34, "Aetina_AIB_MN33_S1": 46, "NVIDIA_IGX_Orin_700": 10,
    "NVIDIA_IGX_T5000": 12, "NVIDIA_IGX_Thor_Developer_Kit_Mini": 15, "NVIDIA_Jetson_AGX_Orin_32GB": 19,
    "NVIDIA_Jetson_AGX_Orin_64GB": 16, "NVIDIA_Jetson_AGX_Orin_Industrial": 16,
    "NVIDIA_Jetson_AGX_Thor_T5000": 15, "NVIDIA_Jetson_AGX_Xavier_32GB": 16, "NVIDIA_Jetson_Nano": 14,
    "NVIDIA_Jetson_Orin_NX_16GB": 20, "NVIDIA_Jetson_Orin_Nano_8GB": 19,
    "NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit": 21, "NVIDIA_Jetson_T4000": 15, "NVIDIA_Jetson_TX2": 16,
    "NVIDIA_Jetson_Xavier_NX_16GB": 16, "Neousys_NRU_120S": 52,
    "Seeed_Studio_reComputer_Industrial_J2012": 51, "Vecow_EAC_2100": 43,
}


def column_info() -> dict[str, tuple[str, str, str]]:
    """column -> (unit, type, description) for every known Products column."""
    info = dict(DERIVED_COLUMN_INFO)
    for (st, a), f in SCHEMA.items():
        src = f"Table row '{st} / {a}'"
        modes = ["base", "super"] if f.get("super") else ["base"]
        for mode in modes:
            cols = field_columns(f, mode)
            for c in cols:
                typ = f["type"]
                unit = f["unit"] or ""
                if typ == "range":
                    typ = "float"
                elif typ == "dims":
                    typ, unit = ("text", "") if c == "dimensions_raw" else ("float", "mm")
                elif typ == "ethernet":
                    typ, unit = ("text", "") if c.endswith("_raw") else ("float", "Gbps")
                desc = f["desc"] + (" (Super mode)" if mode == "super" else "")
                if c.endswith("_min_w") or c.endswith("_min_v"):
                    desc += ", minimum"
                elif c.endswith("_max_w") or c.endswith("_max_v"):
                    desc += ", maximum"
                info.setdefault(c, (unit, typ, f"{desc}. {src}"))
    info["manufacturer"] = ("", "text", "Manufacturer: table row for partners; 'NVIDIA' derived from the file name otherwise")
    return info
