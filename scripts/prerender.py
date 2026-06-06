import json
from pathlib import Path

from fortran_grid_load_forecast_auditor import build_summary
from fortran_grid_load_forecast_auditor.site import render_site


payload = json.loads(Path("fixtures/load_forecast_lanes.json").read_text(encoding="utf-8"))
Path("site").mkdir(exist_ok=True)
Path("site/index.html").write_text(render_site(build_summary(payload)), encoding="utf-8")

