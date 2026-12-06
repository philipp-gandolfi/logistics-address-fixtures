# logistics-address-fixtures

[![tests](https://github.com/philipp-gandolfi/logistics-address-fixtures/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/logistics-address-fixtures/actions/workflows/tests.yml)

**A truck needs more than a street address: building, door, dock, bay or site. logistics-address-fixtures runs twelve logistics address patterns through usaddress, shows which ones fail, and adds a small wrapper that keeps every secondary unit instead of raising an error.**

Independent open-source project. Not affiliated with or endorsed by DataMade. All addresses are invented.

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · usaddress · invented addresses

## Try it in two minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/logistics-address-fixtures?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run `logistics-address demo`. A codespace runs on the free monthly hours of your own GitHub account.

With pip:

```sh
git clone https://github.com/philipp-gandolfi/logistics-address-fixtures
cd logistics-address-fixtures
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
logistics-address demo
```

## What you will see

```text
usaddress 0.5.16; invented addresses.
Case  usaddress.tag               wrapper         Address
L-01  ok                          ok              123 Main St, Chicago, IL 60601
L-02  ok                          ok              1200 W 35th St Ste 300, Chicago, IL 60609
L-03  ok                          ok              2500 S Ashland Ave Dock Door 14, Chicago, IL 60608
L-04  ok                          ok              2500 S Ashland Ave Bay 4, Chicago, IL 60608
L-05  ok                          ok              Suite 200 Dock 3, 1200 W 35th St, Chicago, IL 60609
L-06  RepeatedLabelError          ok              7000 W 71st St Bldg B Dock 7, Bedford Park, IL 60638
L-07  RepeatedLabelError          ok              Bldg 4 Door 12, 1500 Distribution Pkwy, Joliet, IL 60436
L-08  RepeatedLabelError          ok              FTZ 22 Site 5, 1500 Distribution Pkwy, Joliet, IL 60436
L-09  ok                          ok              1500 Distribution Pkwy Whse 2, Joliet, IL 60436
L-10  ok                          ok              Gate 5, 1 Port Rd, Houston, TX 77029
L-11  ok                          ok              Unit 12, 400 Industrial Dr, Elk Grove Village, IL 60007
L-12  ok                          ok              Attn: Receiving, 2500 S Ashland Ave, Chicago, IL 60608
usaddress.tag gets 9 of 12 right; the wrapper 12.
```

## The problem

Distribution centers, ports and industrial parks use addresses with two secondary units, such as a building and a dock door. A parser that fails on those, or drops the door, sends drivers to the wrong side of a large site and turns address data into manual work.

## What it does

- Twelve invented cases list the components a shipper needs: number, street, place, ZIP and the secondary units in order.
- `logistics-address demo` runs each case through `usaddress.tag` and reports what is wrong or missing. With usaddress 0.5.16, addresses with two secondary units of the same kind (building and door, foreign-trade zone and site) raise `RepeatedLabelError`.
- `tag_logistics()` uses `usaddress.parse` and collects repeated unit labels in order, so `Bldg 4 Door 12, 1500 Distribution Pkwy` keeps both units.

## Run the checks

```sh
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
```

## Status: alpha

Twelve cases, all invented and chosen to probe logistics patterns; they are not a sample of real addresses. Labels such as "Trailer Yard" or "Receiving Dept" land in `BuildingName`, which is defensible and not counted as an error. Results depend on the usaddress version printed by the demo.

## How this was built

Requirements, decision rules and acceptance criteria by Philipp Gandolfi. Implemented with AI coding assistants (Claude, ChatGPT); the model that builds a change never reviews it. Acceptance is based on the tests in this repository.

The review fields this project reports (problem, change, what to check, cost, comparison, review date) follow [progress-test](https://github.com/philipp-gandolfi/progress-test).

## Releases and security

Every release carries the wheel, the source archive, an SBOM and signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/logistics-address-fixtures`. Report a security problem privately, see [SECURITY.md](SECURITY.md).

## License

Apache 2.0, see [LICENSE](LICENSE).
