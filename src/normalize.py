"""Pure text / number parsing helpers. No I/O, no state.

Every function here is deterministic and returns None when it cannot parse
its input with certainty. Callers decide what to do with a None (usually: keep
the raw text and raise a QA flag). Nothing here guesses.
"""
from __future__ import annotations

import re
import unicodedata

# --------------------------------------------------------------------------- #
# Text
# --------------------------------------------------------------------------- #
_WS = re.compile(r"\s+")


def norm_text(s: str | None) -> str:
    """NFC-normalise, turn every whitespace run (incl. newlines, NBSP) into one
    space, and strip. Wrapped table cells are rejoined with a single space."""
    if s is None:
        return ""
    s = unicodedata.normalize("NFC", str(s))
    s = s.replace(" ", " ")
    return _WS.sub(" ", s).strip()


def norm_key(s: str | None) -> str:
    """Case- and whitespace-insensitive comparison key."""
    return norm_text(s).casefold()


def snake(s: str) -> str:
    """'Max Ethernet Speed (Gb)' -> 'max_ethernet_speed_gb'."""
    s = norm_text(s).lower()
    s = re.sub(r"[^a-z0-9]+", "_", s)
    return s.strip("_") or "unnamed"


def slug(s: str) -> str:
    s = norm_text(s).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


# --------------------------------------------------------------------------- #
# Attributes: base name, Super mode, unit in the attribute name
# --------------------------------------------------------------------------- #
_SUPER = re.compile(r",?\s*super\s*mode\b", re.IGNORECASE)
_PAREN_TAIL = re.compile(r"\(([^()]*)\)\s*$")

# Units we recognise when they appear in parentheses at the end of an attribute.
ATTR_UNITS = {"gb/s": "GB/s", "tops": "TOPS", "tflops": "TFLOPS", "w": "W",
              "v": "V", "gb": "GB", "°c": "°C", "g": "g", "mm": "mm"}


def parse_attribute(attr: str) -> tuple[str, str, str | None]:
    """Return (attribute_base, mode, unit_from_attribute).

    'Max AI Performance, Super mode (TOPS)' -> ('Max AI Performance (TOPS)', 'super', 'TOPS')
    'Power Envelope, Super mode'            -> ('Power Envelope', 'super', None)
    'Digital I/O Channels (Total)'          -> ('Digital I/O Channels (Total)', 'base', None)
    """
    a = norm_text(attr)
    mode = "base"
    if _SUPER.search(a):
        mode = "super"
        a = norm_text(_SUPER.sub("", a))
    unit = None
    m = _PAREN_TAIL.search(a)
    if m and m.group(1).strip().lower() in ATTR_UNITS:
        unit = ATTR_UNITS[m.group(1).strip().lower()]
    return a, mode, unit


# --------------------------------------------------------------------------- #
# Numbers
# --------------------------------------------------------------------------- #
# A number is either a thousands-separated integer part (1,792 / 2,700.5) or a
# plain number (1792 / 0.236). Commas are only stripped when the token matches
# the thousands pattern exactly, so 'CE, FCC, KC' is never touched.
_NUM = r"[-+]?(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)"
_THOUSANDS = re.compile(r"^[-+]?\d{1,3}(,\d{3})+(\.\d+)?$")

# Value-side unit spellings -> canonical unit.
VALUE_UNITS = {
    "w": "W", "v": "V", "vdc": "V", "gb": "GB", "tb": "TB", "mb": "MB",
    "tops": "TOPS", "tflops": "TFLOPS", "gflops": "GFLOPS",
    "°c": "°C", "° c": "°C", "c": "°C", "g": "g", "kg": "kg", "mm": "mm",
    "gb/s": "GB/s",
}
_UNIT = r"(?P<unit>[A-Za-z°/][A-Za-z°/ ]{0,7}?)"

_SINGLE = re.compile(rf"^(?P<num>{_NUM})\s*{_UNIT}?\s*$")
_RANGE = re.compile(
    rf"^(?P<a>{_NUM})\s*{_UNIT.replace('unit', 'unit_a')}?\s*"
    rf"(?:–|—|~|-|to)\s*(?P<b>{_NUM})\s*{_UNIT}?\s*$",
    re.IGNORECASE,
)


def to_number(token: str) -> float | None:
    """'1,792' -> 1792.0, '-25' -> -25.0, '8.064' -> 8.064. Else None."""
    t = norm_text(token)
    if _THOUSANDS.match(t):
        t = t.replace(",", "")
    try:
        return float(t)
    except ValueError:
        return None


def canon_unit(u: str | None) -> str | None:
    if u is None:
        return None
    k = norm_text(u).lower()
    if not k:
        return None
    return VALUE_UNITS.get(k, norm_text(u))


def parse_number(value: str) -> tuple[float, str | None] | None:
    """'2,700 g' -> (2700.0, 'g'); '-25 °C' -> (-25.0, '°C'); '273' -> (273.0, None).
    Returns None if the whole string is not exactly one number (+ optional unit)."""
    m = _SINGLE.match(norm_text(value))
    if not m:
        return None
    n = to_number(m.group("num"))
    if n is None:
        return None
    return n, canon_unit(m.group("unit"))


def parse_range(value: str) -> tuple[float, float, str | None] | None:
    """'15–40 W' -> (15, 40, 'W'); '-25 to 80 °C' -> (-25, 80, '°C');
    '12-24 V' -> (12, 24, 'V'); '5 ~ 10' -> (5, 10, None).
    A single value ('-25 °C') is NOT a range and returns None."""
    m = _RANGE.match(norm_text(value))
    if not m:
        return None
    a, b = to_number(m.group("a")), to_number(m.group("b"))
    if a is None or b is None:
        return None
    ua, ub = canon_unit(m.group("unit_a")), canon_unit(m.group("unit"))
    if ua and ub and ua != ub:
        return None
    return a, b, ub or ua


def parse_bool(value: str) -> bool | None:
    k = norm_key(value)
    if k in {"yes", "y", "true", "supported"}:
        return True
    if k in {"no", "n", "false", "not supported", "none"}:
        return False
    return None


_DIM_SPLIT = re.compile(r"\s*[×xX*]\s*")


def parse_dims(value: str) -> tuple[list[float], str | None] | None:
    """'115 × 41 × 227.2 mm' -> ([115, 41, 227.2], 'mm'). Order kept as given."""
    v = norm_text(value)
    m = re.match(r"^(?P<body>.*?)\s*(?P<unit>mm|cm|in)?\s*$", v)
    body, unit = m.group("body"), m.group("unit")
    parts = _DIM_SPLIT.split(body)
    if not 2 <= len(parts) <= 3:
        return None
    nums = [to_number(p) for p in parts]
    if any(n is None for n in nums):
        return None
    return nums, unit


_ETH = re.compile(r"^(?P<n>\d+(?:\.\d+)?)\s*(?P<p>[GM])b(?:E|ps|it/s)?$", re.IGNORECASE)


def parse_ethernet_gbps(value: str) -> float | None:
    """'1GbE' -> 1.0, '25GbE' -> 25.0, '100Mbps' -> 0.1."""
    m = _ETH.match(norm_text(value))
    if not m:
        return None
    n = float(m.group("n"))
    return n if m.group("p").upper() == "G" else n / 1000.0


def clean_num(x: float | None):
    """Store whole floats as int so Excel shows 2048, not 2048.0."""
    if x is None:
        return None
    return int(x) if float(x).is_integer() else x
