from pathlib import Path

sql = Path("sql/load_forecast_contract.sql").read_text(encoding="utf-8").lower()
required = ["create view", "grid_load_forecast_auditor", "reserve_margin_percent", "weather_error_degrees", "operator_override_count"]
missing = [token for token in required if token not in sql]
if missing:
    raise SystemExit(f"missing sql contract token(s): {', '.join(missing)}")
print("sql contract ok")

