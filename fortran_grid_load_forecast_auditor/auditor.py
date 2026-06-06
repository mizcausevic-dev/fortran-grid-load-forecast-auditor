from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ForecastFinding:
    lane_id: str
    region: str
    score: float
    posture: str
    mw_variance: int
    owner: str
    next_action: str


@dataclass(frozen=True)
class ForecastSummary:
    estate: str
    aggregate_score: float
    escalation_lanes: int
    total_mw_variance: int
    primary_recommendation: str
    findings: list[ForecastFinding]


def _num(lane: dict[str, Any], key: str) -> float:
    try:
        return float(lane[key])
    except KeyError as exc:
        raise ValueError(f"Missing required lane field: {key}") from exc


def score_lane(lane: dict[str, Any]) -> ForecastFinding:
    forecast = max(_num(lane, "forecast_mw"), 1)
    actual = _num(lane, "actual_mw")
    variance = abs(actual - forecast)
    variance_score = min(variance / forecast, 0.25) * 220
    reserve_score = max(0, 15 - _num(lane, "reserve_margin_percent")) * 3.4
    weather_score = _num(lane, "weather_error_degrees") * 3.8
    outage_score = min(_num(lane, "outage_mw") / 20, 30)
    override_score = _num(lane, "operator_override_count") * 2.4
    score = round(min(100.0, variance_score + reserve_score + weather_score + outage_score + override_score), 2)
    posture = "escalate" if score >= 70 else "watch" if score >= 45 else "contained"
    return ForecastFinding(
        lane_id=str(lane["lane_id"]),
        region=str(lane["region"]),
        score=score,
        posture=posture,
        mw_variance=int(round(variance)),
        owner=str(lane["owner"]),
        next_action=str(lane["next_action"]),
    )


def build_summary(payload: dict[str, Any]) -> ForecastSummary:
    lanes = payload.get("lanes") or []
    if not lanes:
        raise ValueError("At least one grid load forecast lane is required.")
    findings = sorted((score_lane(lane) for lane in lanes), key=lambda item: item.score, reverse=True)
    aggregate = round(sum(item.score for item in findings) / len(findings), 2)
    escalation_lanes = sum(1 for item in findings if item.posture == "escalate")
    total_variance = sum(item.mw_variance for item in findings)
    return ForecastSummary(
        estate=str(payload.get("estate", "Grid load forecast estate")),
        aggregate_score=aggregate,
        escalation_lanes=escalation_lanes,
        total_mw_variance=total_variance,
        primary_recommendation=f"{findings[0].lane_id}: {findings[0].next_action}",
        findings=findings,
    )

