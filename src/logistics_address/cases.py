"""Logistics address patterns with the components a shipper needs from each.

All addresses are invented. `units` lists the secondary units (building, door, dock, bay,
suite, site) a carrier needs to find the right place at a large site.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Case:
    id: str
    address: str
    number: str
    street: str
    place: str
    zip: str
    units: tuple[str, ...]


CASES: list[Case] = [
    Case("L-01", "123 Main St, Chicago, IL 60601", "123", "Main", "Chicago", "60601", ()),
    Case(
        "L-02",
        "1200 W 35th St Ste 300, Chicago, IL 60609",
        "1200",
        "35th",
        "Chicago",
        "60609",
        ("Ste 300",),
    ),
    Case(
        "L-03",
        "2500 S Ashland Ave Dock Door 14, Chicago, IL 60608",
        "2500",
        "Ashland",
        "Chicago",
        "60608",
        ("Dock Door 14",),
    ),
    Case(
        "L-04",
        "2500 S Ashland Ave Bay 4, Chicago, IL 60608",
        "2500",
        "Ashland",
        "Chicago",
        "60608",
        ("Bay 4",),
    ),
    Case(
        "L-05",
        "Suite 200 Dock 3, 1200 W 35th St, Chicago, IL 60609",
        "1200",
        "35th",
        "Chicago",
        "60609",
        ("Suite 200", "Dock 3"),
    ),
    Case(
        "L-06",
        "7000 W 71st St Bldg B Dock 7, Bedford Park, IL 60638",
        "7000",
        "71st",
        "Bedford Park",
        "60638",
        ("Bldg B", "Dock 7"),
    ),
    Case(
        "L-07",
        "Bldg 4 Door 12, 1500 Distribution Pkwy, Joliet, IL 60436",
        "1500",
        "Distribution",
        "Joliet",
        "60436",
        ("Bldg 4", "Door 12"),
    ),
    Case(
        "L-08",
        "FTZ 22 Site 5, 1500 Distribution Pkwy, Joliet, IL 60436",
        "1500",
        "Distribution",
        "Joliet",
        "60436",
        ("FTZ 22", "Site 5"),
    ),
    Case(
        "L-09",
        "1500 Distribution Pkwy Whse 2, Joliet, IL 60436",
        "1500",
        "Distribution",
        "Joliet",
        "60436",
        ("Whse 2",),
    ),
    Case(
        "L-10", "Gate 5, 1 Port Rd, Houston, TX 77029", "1", "Port", "Houston", "77029", ("Gate 5",)
    ),
    Case(
        "L-11",
        "Unit 12, 400 Industrial Dr, Elk Grove Village, IL 60007",
        "400",
        "Industrial",
        "Elk Grove Village",
        "60007",
        ("Unit 12",),
    ),
    Case(
        "L-12",
        "Attn: Receiving, 2500 S Ashland Ave, Chicago, IL 60608",
        "2500",
        "Ashland",
        "Chicago",
        "60608",
        (),
    ),
]
