module load_forecast_audit
  implicit none
contains
  real function absolute_variance(forecast_mw, actual_mw)
    real, intent(in) :: forecast_mw, actual_mw
    absolute_variance = abs(actual_mw - forecast_mw)
  end function absolute_variance

  real function reserve_pressure_score(reserve_margin_percent)
    real, intent(in) :: reserve_margin_percent
    reserve_pressure_score = max(0.0, 15.0 - reserve_margin_percent) * 3.4
  end function reserve_pressure_score

  logical function requires_operator_review(variance_mw, reserve_margin_percent)
    real, intent(in) :: variance_mw, reserve_margin_percent
    requires_operator_review = variance_mw >= 250.0 .or. reserve_margin_percent < 10.0
  end function requires_operator_review
end module load_forecast_audit

