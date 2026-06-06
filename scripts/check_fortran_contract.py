from pathlib import Path

source = Path("fortran/load_forecast_audit.f90").read_text(encoding="utf-8").lower()
required = ["module load_forecast_audit", "absolute_variance", "reserve_pressure_score", "requires_operator_review"]
missing = [token for token in required if token not in source]
if missing:
    raise SystemExit(f"missing Fortran contract token(s): {', '.join(missing)}")
print("fortran contract ok")

