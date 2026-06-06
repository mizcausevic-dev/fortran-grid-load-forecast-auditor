# fortran-grid-load-forecast-auditor

[![ci](https://github.com/mizcausevic-dev/fortran-grid-load-forecast-auditor/actions/workflows/ci.yml/badge.svg)](https://github.com/mizcausevic-dev/fortran-grid-load-forecast-auditor/actions/workflows/ci.yml)
[![pages](https://github.com/mizcausevic-dev/fortran-grid-load-forecast-auditor/actions/workflows/pages.yml/badge.svg)](https://github.com/mizcausevic-dev/fortran-grid-load-forecast-auditor/actions/workflows/pages.yml)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](LICENSE)

Fortran Grid Load Forecast Auditor turns forecast variance, reserve pressure, weather drift, outage exposure, and operator overrides into one board-readable energy-planning proof.

## Why this exists

- Grid risk gets opaque when load forecasts, reserve margin, outages, and operator overrides are reviewed separately.
- Fortran is a durable signal for scientific and utility modeling work, especially where numerical correctness and legacy models matter.
- This repo gives practical Energy / Utilities / Fortran proof without exposing real grid telemetry or operational controls.

## Screenshots

![Overview proof](screenshots/01-overview-proof.png)

![Forecast proof](screenshots/02-ledger-proof.png)

## What it includes

- Python scoring model and CLI.
- Fortran numerical audit contract.
- SQL evidence contract for reviewed forecast fields.
- Static GitHub Pages executive surface.
- Synthetic grid-load forecast fixture data.
- CI, Pages deploy, smoke checks, screenshots, docs, and security notes.

## Local run

```bash
python -m pip install -e .
python -m unittest discover -s tests
python scripts/run_demo.py
python scripts/check_sql.py
python scripts/check_fortran_contract.py
python scripts/prerender.py
python scripts/smoke_check.py
```

## CLI

```bash
fortran-grid-load-forecast-auditor fixtures/load_forecast_lanes.json
fortran-grid-load-forecast-auditor fixtures/load_forecast_lanes.json --format json
```

## Board question answered

> Where is load forecast drift eroding reserve margin, and which region needs operator action before the next peak-risk window?

