"""Command line: logistics-address demo."""

from __future__ import annotations

import argparse
from importlib.metadata import version

from logistics_address import __version__
from logistics_address.cases import CASES
from logistics_address.parse import correct, tag_logistics, tag_plain


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="logistics-address")
    parser.add_argument("--version", action="version", version=f"logistics-address {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="run every case through usaddress and the wrapper")
    parser.parse_args(argv)
    print(f"usaddress {version('usaddress')}; invented addresses.")
    print(f"{'Case':<6}{'usaddress.tag':<28}{'wrapper':<16}Address")
    plain_ok = wrapped_ok = 0
    for c in CASES:
        p, w = correct(c, tag_plain(c.address)), correct(c, tag_logistics(c.address))
        plain_ok += not p
        wrapped_ok += not w
        print(f"{c.id:<6}{', '.join(p) or 'ok':<28}{', '.join(w) or 'ok':<16}{c.address}")
    print(f"usaddress.tag gets {plain_ok} of {len(CASES)} right; the wrapper {wrapped_ok}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
