import json
import unittest
from pathlib import Path

from fortran_grid_load_forecast_auditor import build_summary, score_lane


FIXTURE = json.loads(Path("fixtures/load_forecast_lanes.json").read_text(encoding="utf-8"))


class GridLoadForecastAuditorTests(unittest.TestCase):
    def test_prioritizes_summer_peak(self) -> None:
        summary = build_summary(FIXTURE)
        self.assertEqual(summary.findings[0].lane_id, "summer-peak-north")
        self.assertEqual(summary.escalation_lanes, 1)
        self.assertEqual(summary.total_mw_variance, 820)
        self.assertIn("peak-load model", summary.primary_recommendation)

    def test_coastal_wind_is_contained(self) -> None:
        finding = score_lane(FIXTURE["lanes"][2])
        self.assertEqual(finding.posture, "contained")
        self.assertLess(finding.score, 45)

    def test_requires_lane(self) -> None:
        with self.assertRaisesRegex(ValueError, "At least one grid load forecast lane is required."):
            build_summary({"lanes": []})


if __name__ == "__main__":
    unittest.main()
