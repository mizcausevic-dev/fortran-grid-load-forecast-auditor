# Architecture

This repo is a synthetic grid-load forecast audit surface. It does not connect to SCADA, utility control rooms, ISO/RTO systems, telemetry feeds, or production energy systems.

## Layers

- `fixtures/load_forecast_lanes.json` provides synthetic reviewed load-forecast lanes.
- `fortran/load_forecast_audit.f90` documents the numerical forecast-audit contract in Fortran.
- `fortran_grid_load_forecast_auditor/auditor.py` scores operator posture.
- `sql/load_forecast_contract.sql` names the reviewed fields expected from a warehouse view.
- `scripts/prerender.py` writes the static GitHub Pages artifact.

## Safety boundary

No credentials, real grid telemetry, outage plans, customer usage, market bids, or operational control data belong in this repository.

