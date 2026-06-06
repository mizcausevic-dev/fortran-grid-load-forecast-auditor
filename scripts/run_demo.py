import json
from pathlib import Path

from fortran_grid_load_forecast_auditor import build_summary


summary = build_summary(json.loads(Path("fixtures/load_forecast_lanes.json").read_text(encoding="utf-8")))
print(f"estate={summary.estate}")
print(f"score={summary.aggregate_score:g}")
print(f"escalation={summary.escalation_lanes}")
print(f"mw_variance={summary.total_mw_variance}")
print(f"recommendation={summary.primary_recommendation}")

