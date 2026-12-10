"""Raw rows -> Products / Products_Sources / Specs_Long / Compatibility.

Driven entirely by schema.SCHEMA. Unknown attributes are never dropped: they
go to Specs_Long and to an other__<name> column in Products, with a QA flag.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .extract import FileExtraction, RawRow
from .normalize import (clean_num, norm_key, norm_text, parse_attribute, parse_bool, parse_dims,
                        parse_ethernet_gbps, parse_number, parse_range, snake)
from .schema import CATEGORIES, PRODUCT_COLUMNS, SCHEMA, SPEC_TYPES, field_columns, lookup
from .summary import extract_summary_facts

CONF_RANK = {"high": 0, "medium": 1, "low": 2}

SPECS_LONG_COLUMNS = [
    "product_id", "product_name", "spec_type", "attribute_raw", "attribute_base", "mode",
    "value_raw", "value_num", "value_min", "value_max", "unit", "canonical_column",
    "source_file", "source_page", "extraction_method", "confidence",
]


@dataclass
class Catalog:
    products: list[dict] = field(default_factory=list)
    sources: list[dict] = field(default_factory=list)
    columns: list[str] = field(default_factory=list)
    specs_long: list[dict] = field(default_factory=list)
    compatibility: list[dict] = field(default_factory=list)
    flags: list[dict] = field(default_factory=list)


def _src(fx: FileExtraction, page, method) -> str:
    return f"{fx.file} | p.{page} | {method}"


class _ProductBuilder:
    def __init__(self, fx: FileExtraction):
        self.fx = fx
        self.v: dict[str, object] = {}
        self.s: dict[str, str] = {}
        self.long: list[dict] = []
        self.flags: list[dict] = []
        self.seen: dict[tuple, RawRow] = {}
        self.has_manufacturer_row = False

    def flag(self, sev, check, detail, page=None):
        self.flags.append({"severity": sev, "product_id": self.fx.product_id, "check": check,
                           "detail": detail, "source_file": self.fx.file, "source_page": page})

    def put(self, col, value, src):
        if value is None or value == "":
            return
        if col in self.v:
            return              # first value wins; duplicates are flagged by the caller
        self.v[col] = value
        self.s[col] = src

    def put_other(self, attr_raw, raw, src):
        col = "other__" + snake(attr_raw)
        self.put(col, raw, src)
        return col

    # ------------------------------------------------------------------ #
    def add_row(self, r: RawRow):
        st, attr, val = norm_text(r.spec_type), norm_text(r.attribute), norm_text(r.value)
        page = r.page
        src = _src(self.fx, page, r.method)
        base, mode, attr_unit = parse_attribute(attr)
        long = {
            "product_id": self.fx.product_id, "spec_type": st, "attribute_raw": attr,
            "attribute_base": base, "mode": mode, "value_raw": val, "value_num": None,
            "value_min": None, "value_max": None, "unit": None, "canonical_column": None,
            "source_file": self.fx.file, "source_page": page, "extraction_method": r.method,
            "confidence": r.confidence,
        }
        self.long.append(long)

        # Sanity checks
        if not (st and attr and val):
            self.flag("error", "incomplete_row", f"Row does not have 3 non-empty fields: {(st, attr, val)}", page)
        if st and st not in SPEC_TYPES:
            self.flag("warn", "unknown_spec_type", f"Spec type '{st}' not in vocabulary (row kept): {attr}", page)
        dkey = (norm_key(st), norm_key(base), mode)
        if dkey in self.seen:
            self.flag("warn", "duplicate_attribute",
                      f"'{st} / {attr}' appears twice (p.{self.seen[dkey].page} and p.{page}); "
                      f"Products keeps the first, Specs_Long keeps both", page)
        else:
            self.seen[dkey] = r
        if norm_key(attr) == "manufacturer":
            self.has_manufacturer_row = True

        key, st_ok = lookup(st, base)
        f = SCHEMA.get(key) if key else None
        if f and mode == "super" and not f.get("super"):
            f = None
        if f is None:
            col = self.put_other(attr, val, src)
            long["canonical_column"] = col
            self.flag("warn", "unmapped_attribute",
                      f"'{st} / {attr}' not in schema; kept as {col} (raw text)", page)
            return
        if not st_ok:
            self.flag("warn", "spec_type_mismatch",
                      f"'{attr}' filed under '{st}', schema expects '{key[0]}'; mapped by attribute name", page)
        self._map(f, mode, attr, val, attr_unit, src, page, long)

    def _unit_ok(self, f, unit_val, attr_unit, attr, val, page) -> bool:
        exp = f["unit"]
        got = unit_val or attr_unit
        if exp is None:
            if unit_val:
                self.flag("warn", "unexpected_unit", f"'{attr}' = '{val}' has unit '{unit_val}' but schema has none", page)
                return False
            return True
        if got is None:
            self.flag("info", "unit_from_schema", f"'{attr}' = '{val}' states no unit; schema unit '{exp}' applies", page)
            return True
        if got != exp:
            self.flag("warn", "unit_mismatch", f"'{attr}' = '{val}': unit '{got}' != expected '{exp}'; kept as raw text", page)
            return False
        return True

    def _fail(self, attr, val, src, page, long, why):
        col = self.put_other(attr, val, src)
        long["canonical_column"] = col
        self.flag("warn", "parse_failed", f"'{attr}' = '{val}': {why}; kept as {col} (raw text)", page)

    def _map(self, f, mode, attr, val, attr_unit, src, page, long):
        t = f["type"]
        cols = field_columns(f, mode)
        if t == "text":
            self.put(cols[0], val, src)
        elif t == "bool":
            b = parse_bool(val)
            if b is None:
                return self._fail(attr, val, src, page, long, "not a Yes/No value")
            self.put(cols[0], b, src)
        elif t in ("int", "float"):
            p = parse_number(val)
            if p is None:
                return self._fail(attr, val, src, page, long, "not a single number")
            n, u = p
            if not self._unit_ok(f, u, attr_unit, attr, val, page):
                return self._fail(attr, val, src, page, long, "unit check failed")
            if t == "int" and not float(n).is_integer():
                return self._fail(attr, val, src, page, long, "expected an integer")
            self.put(cols[0], clean_num(n), src)
            long.update(value_num=clean_num(n), unit=f["unit"])
        elif t == "range":
            p = parse_range(val)
            if p is None:
                single = parse_number(val)
                if single is None:
                    return self._fail(attr, val, src, page, long, "not a range")
                p = (single[0], single[0], single[1])
                self.flag("info", "single_value_range", f"'{attr}' = '{val}' is one value; stored as min = max", page)
            lo, hi, u = p
            if not self._unit_ok(f, u, attr_unit, attr, val, page):
                return self._fail(attr, val, src, page, long, "unit check failed")
            self.put(cols[0], clean_num(lo), src)
            self.put(cols[1], clean_num(hi), src)
            long.update(value_min=clean_num(lo), value_max=clean_num(hi), unit=f["unit"])
        elif t == "dims":
            self.put(cols[0], val, src)
            p = parse_dims(val)
            if p is None:
                self.flag("warn", "parse_failed", f"'{attr}' = '{val}': dimensions not parsed; raw kept", page)
            else:
                nums, u = p
                if u not in (None, "mm"):
                    self.flag("warn", "unit_mismatch", f"'{attr}' = '{val}': unit '{u}' != mm; raw kept", page)
                else:
                    for c, n in zip(cols[1:], nums):
                        self.put(c, clean_num(n), src)
                    long.update(unit="mm")
        elif t == "ethernet":
            self.put(cols[0], val, src)
            g = parse_ethernet_gbps(val)
            if g is None:
                self.flag("warn", "parse_failed", f"'{attr}' = '{val}': Ethernet speed not parsed; raw kept", page)
            else:
                self.put(cols[1], clean_num(g), src)
                long.update(value_num=clean_num(g), unit="Gbps")
        long["canonical_column"] = ", ".join(cols)

    # ------------------------------------------------------------------ #
    def finish(self) -> None:
        fx = self.fx
        self.v["product_id"] = fx.product_id
        self.s["product_id"] = fx.product_id      # row key, repeated so the sheets can be joined
        self.put("source_file", fx.file, "derived: input file name")
        if fx.title:
            self.put("product_name", fx.title, f"{fx.file} | p.1 | title ({fx.title_source})")
        else:
            self.put("product_name", fx.file.rsplit(".", 1)[0].replace("_datasheet", "").replace("_", " "),
                     "derived: file name (no title found)")

        if "manufacturer" not in self.v:
            if fx.file.upper().startswith("NVIDIA_"):
                self.put("manufacturer", "NVIDIA", "derived: filename prefix")
            else:
                self.flag("warn", "manufacturer_missing", "No Manufacturer row and file name is not NVIDIA_*")

        dt = self.v.get("device_type_raw")
        if dt and norm_key(dt) in CATEGORIES:
            self.put("category", CATEGORIES[norm_key(dt)], "derived: Device Type")
        elif dt:
            self.put("category", dt, "derived: Device Type (unrecognised value, copied)")
            self.flag("warn", "unknown_device_type", f"Device Type '{dt}' not in known categories")
        elif self.has_manufacturer_row:
            self.put("category", "Partner System", "derived: Manufacturer row present, no Device Type")
        else:
            self.flag("warn", "category_unknown", "Neither Device Type nor Manufacturer row; category left blank")

        cp = self.v.get("compute_platforms")
        if cp:
            plat = norm_text(str(cp).replace("NVIDIA", ""))
            self.put("platform", plat, "derived: Compute Platforms")

        if fx.summary:
            ssrc = f"{fx.file} | p.{fx.summary_page} | summary"
            self.put("summary_text", fx.summary, ssrc)
            for col, val in extract_summary_facts(fx.summary).items():
                assert col.startswith("summary__"), "summary values may only fill summary__ columns"
                self.put(col, val, f"{fx.file} | p.{fx.summary_page} | summary_regex")
                isnum = isinstance(val, (int, float)) and not isinstance(val, bool)
                self.long.append({
                    "product_id": fx.product_id, "spec_type": "Summary", "attribute_raw": col.replace("summary__", ""),
                    "attribute_base": col.replace("summary__", ""), "mode": "base", "value_raw": str(val),
                    "value_num": val if isnum else None, "value_min": None, "value_max": None,
                    "unit": "USD" if col == "summary__price_usd" else None, "canonical_column": col,
                    "source_file": fx.file, "source_page": fx.summary_page,
                    "extraction_method": "summary_regex", "confidence": "medium",
                })

        table_conf = [r.confidence for r in fx.rows]
        if table_conf:
            worst = max(table_conf, key=lambda c: CONF_RANK.get(c, 3))
            self.put("extraction_confidence", worst, "derived: worst confidence over table rows")
        for row in self.long:
            row["product_name"] = self.v.get("product_name")


def _split_list(s) -> list[str]:
    return [norm_text(x) for x in str(s).replace(";", ",").split(",") if norm_text(x)]


def build_catalog(extractions: list[FileExtraction]) -> Catalog:
    cat = Catalog()
    builders = []
    for fx in extractions:
        if fx.status == "FAILED":
            cat.flags.extend(fx.flags)
            continue
        b = _ProductBuilder(fx)
        for r in fx.rows:
            b.add_row(r)
        b.finish()
        builders.append(b)
        cat.flags.extend(fx.flags)
        cat.flags.extend(b.flags)

    others = sorted({c for b in builders for c in b.v if c.startswith("other__")})
    cols = [c for c in PRODUCT_COLUMNS if c != "extraction_confidence"] + others + ["extraction_confidence"]
    cat.columns = cols
    for b in builders:
        cat.products.append({c: b.v.get(c) for c in cols})
        cat.sources.append({c: b.s.get(c) for c in cols})
        cat.specs_long.extend({c: row.get(c) for c in SPECS_LONG_COLUMNS} for row in b.long)

    cat.compatibility = build_compatibility(cat.products, cat.sources)
    return cat


def _gb(x) -> str:
    return f"{clean_num(x)}"


def build_compatibility(products: list[dict], sources: list[dict]) -> list[dict]:
    """One row per (product, compatible module family / specific module).

    catalog_modules_in_same_family: the catalog's System-on-Modules in that family.
    match_note: for a module, whether that exact module has a datasheet here; for a
    family on a partner system, a warning when the system's memory differs from
    every catalog module in the family (i.e. it likely ships another variant)."""
    soms = [p for p in products if p.get("category") == "System-on-Module"]
    names = {norm_key(p["product_name"]): p for p in products if p.get("product_name")}

    def family_members(family: str) -> list[dict]:
        return [m for m in soms
                if norm_key(family) in [norm_key(x) for x in _split_list(m.get("compute_module_families") or "")]]

    out = []
    for p, s in zip(products, sources):
        fams = _split_list(p.get("compute_module_families") or "")
        for rel, col in (("module_family", "compute_module_families"), ("module", "compute_modules")):
            if not p.get(col):
                continue
            for item in _split_list(p[col]):
                note = None
                if rel == "module_family":
                    members = family_members(item)
                    same_family = "; ".join(m["product_name"] for m in members)
                    in_cat = bool(members)
                    mem = p.get("memory_gb")
                    mem_known = [m for m in members if m.get("memory_gb") is not None]
                    if (p.get("category") == "Partner System" and mem is not None and mem_known
                            and all(m["memory_gb"] != mem for m in mem_known)):
                        note = (f"Family match only. The system's memory ({_gb(mem)} GB) suggests a different "
                                f"variant than the catalog module(s)")
                else:
                    exact = names.get(norm_key(item))
                    in_cat = bool(exact and exact.get("category") == "System-on-Module")
                    members = [m for f in fams for m in family_members(f)]
                    same_family = "; ".join(dict.fromkeys(m["product_name"] for m in members)) or None
                    if in_cat:
                        note = f"{item}: datasheet in catalog"
                    else:
                        note = f"{item}: no datasheet in catalog"
                        variants = [f"{_gb(m['memory_gb'])}GB" for m in members if m.get("memory_gb") is not None]
                        if len(variants) == 1:
                            note += f"; the {variants[0]} variant is a different SKU"
                        elif variants:
                            note += f"; the {', '.join(variants)} variants are different SKUs"
                out.append({
                    "product_id": p["product_id"], "product_name": p["product_name"], "category": p.get("category"),
                    "relation": rel, "compatible_with": item,
                    "catalog_modules_in_same_family": same_family or None,
                    "module_in_catalog": in_cat, "match_note": note, "source": s.get(col),
                })
    return out
