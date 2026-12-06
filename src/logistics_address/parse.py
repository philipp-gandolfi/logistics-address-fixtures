"""usaddress as is, and a wrapper that keeps every secondary unit."""

from __future__ import annotations

from dataclasses import dataclass, field

import usaddress

from logistics_address.cases import Case

UNIT_TYPES = ("OccupancyType", "SubaddressType")
UNIT_IDS = ("OccupancyIdentifier", "SubaddressIdentifier")


@dataclass
class Parsed:
    fields: dict[str, str] = field(default_factory=dict)
    units: list[str] = field(default_factory=list)
    error: str = ""


def tag_plain(address: str) -> Parsed:
    """usaddress.tag, reporting a RepeatedLabelError instead of raising it."""
    try:
        tagged, _kind = usaddress.tag(address)
    except usaddress.RepeatedLabelError:
        return Parsed(error="RepeatedLabelError")
    fields = {str(k): str(v) for k, v in tagged.items()}
    units = []
    for t, i in zip(UNIT_TYPES, UNIT_IDS, strict=True):
        if t in fields and i in fields:
            units.append(f"{fields[t]} {fields[i]}")
    return Parsed(fields=fields, units=units)


def tag_logistics(address: str) -> Parsed:
    """Like tag_plain, but collects repeated unit labels in order instead of failing."""
    tokens: list[tuple[str, str]] = [(str(t), str(lbl)) for t, lbl in usaddress.parse(address)]
    fields: dict[str, list[str]] = {}
    units: list[str] = []
    pending_type: list[str] = []
    for token, label in tokens:
        clean = token.strip(",")
        if label in UNIT_TYPES:
            pending_type.append(clean)
        elif label in UNIT_IDS:
            units.append(" ".join([*pending_type, clean]).strip())
            pending_type = []
        else:
            fields.setdefault(label, []).append(clean)
    return Parsed(fields={k: " ".join(v) for k, v in fields.items()}, units=units)


def correct(case: Case, parsed: Parsed) -> list[str]:
    """Which of the components a shipper needs are wrong or missing."""
    if parsed.error:
        return [parsed.error]
    wrong = []
    for label, expected in (
        ("AddressNumber", case.number),
        ("StreetName", case.street),
        ("PlaceName", case.place),
        ("ZipCode", case.zip),
    ):
        if parsed.fields.get(label) != expected:
            wrong.append(label)
    if tuple(parsed.units) != case.units:
        wrong.append("units")
    return wrong
