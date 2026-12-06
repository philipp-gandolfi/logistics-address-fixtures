from logistics_address.cases import CASES
from logistics_address.cli import main
from logistics_address.parse import correct, tag_logistics, tag_plain


def case(case_id: str):  # type: ignore[no-untyped-def]
    return next(c for c in CASES if c.id == case_id)


def test_plain_street_address_is_fine_in_both() -> None:
    c = case("L-01")
    assert correct(c, tag_plain(c.address)) == []
    assert correct(c, tag_logistics(c.address)) == []


def test_two_secondary_units_break_plain_tag() -> None:
    c = case("L-07")
    assert tag_plain(c.address).error == "RepeatedLabelError"
    w = tag_logistics(c.address)
    assert w.units == ["Bldg 4", "Door 12"] and correct(c, w) == []


def test_wrapper_keeps_suite_and_dock() -> None:
    c = case("L-05")
    assert tag_logistics(c.address).units == ["Suite 200", "Dock 3"]


def test_demo(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["demo"]) == 0
    assert "RepeatedLabelError" in capsys.readouterr().out


import pytest  # noqa: E402


@pytest.mark.parametrize("case_id", ["L-06", "L-07", "L-08"])
def test_documented_usaddress_failures(case_id: str) -> None:
    """These fail in usaddress 0.5.16 with RepeatedLabelError; the wrapper keeps both units."""
    c = case(case_id)
    assert tag_plain(c.address).error == "RepeatedLabelError"
    assert correct(c, tag_logistics(c.address)) == []
