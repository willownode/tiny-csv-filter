# tiny-csv-filter

> Lightweight Python CLI utility (dd2dc4) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/willownode/tiny-csv-filter.git
cd tiny-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "relay; bravo; ledger"
csv-filter --verbose
```

## Highlights

- Build `0.2.5` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 willownode.
