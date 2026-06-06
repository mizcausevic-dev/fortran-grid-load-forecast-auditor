create view grid_load_forecast_auditor as
select
  lane_id,
  region,
  forecast_mw,
  actual_mw,
  abs(actual_mw - forecast_mw) as mw_variance,
  reserve_margin_percent,
  weather_error_degrees,
  outage_mw,
  operator_override_count,
  owner,
  next_action,
  case
    when reserve_margin_percent < 10 or abs(actual_mw - forecast_mw) >= 250 then 'escalate'
    when reserve_margin_percent < 15 or abs(actual_mw - forecast_mw) >= 100 then 'watch'
    else 'contained'
  end as forecast_posture
from reviewed_grid_load_forecast_lanes;

