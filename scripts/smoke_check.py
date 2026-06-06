from pathlib import Path

html = Path("site/index.html").read_text(encoding="utf-8")
required = [
    "Fortran Grid Load Forecast Auditor",
    "Load forecast drift stays visible",
    "summer-peak-north",
    "industrial-evening-ramp",
]
missing = [token for token in required if token not in html]
if missing:
    raise SystemExit(f"missing site marker(s): {', '.join(missing)}")
print("smoke ok")

