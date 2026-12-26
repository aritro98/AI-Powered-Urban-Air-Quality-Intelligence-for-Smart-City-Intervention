import math

import pytest

from models.timeseries import (
    MIN_HISTORY_POINTS,
    backtest,
    holt_linear_forecast,
    holt_winters_additive,
    seasonal_naive_forecast,
)


def test_seasonal_naive_empty_series_returns_zeros():
    assert seasonal_naive_forecast([], season_length=4, steps_ahead=3) == [0, 0, 0]


def test_seasonal_naive_short_series_repeats_last_value():
    assert seasonal_naive_forecast([12.5, 13.0], season_length=4, steps_ahead=3) == [13.0] * 3


def test_seasonal_naive_returns_requested_horizon():
    series = [10, 20, 30, 40, 11, 21, 31, 41]
    forecast = seasonal_naive_forecast(series, season_length=4, steps_ahead=6)
    assert len(forecast) == 6
    assert all(math.isfinite(value) for value in forecast)


def test_holt_winters_uses_seasonal_naive_for_short_history():
    series = [10, 12, 14, 16]
    expected = seasonal_naive_forecast(series, season_length=4, steps_ahead=3)
    actual = holt_winters_additive(series, season_length=4, steps_ahead=3)
    assert actual == expected


def test_holt_winters_returns_constant_forecast_for_constant_series():
    forecast = holt_winters_additive([50.0] * 12, season_length=4, steps_ahead=5)
    assert forecast == [50.0] * 5


def test_holt_winters_returns_requested_horizon_for_two_or_more_seasons():
    series = [20 + (i % 24) for i in range(72)]
    forecast = holt_winters_additive(series, season_length=24, steps_ahead=12)
    assert len(forecast) == 12
    assert all(math.isfinite(value) for value in forecast)


def test_holt_linear_handles_empty_and_single_value_series():
    assert holt_linear_forecast([], steps_ahead=2) == [0, 0]
    assert holt_linear_forecast([7.5], steps_ahead=3) == [7.5, 7.5, 7.5]


def test_backtest_returns_none_when_history_is_insufficient():
    assert backtest([10.0] * (MIN_HISTORY_POINTS + 23), holdout=24) is None


def test_backtest_returns_comparable_predictions_when_history_is_sufficient():
    series = [30 + (i % 24) * 0.5 for i in range(MIN_HISTORY_POINTS + 48)]
    result = backtest(series, holdout=24)

    assert result is not None
    assert result["model_name"] in {"holt_winters_additive", "seasonal_naive_fallback"}
    assert result["rmse_model"] >= 0
    assert result["rmse_persistence"] >= 0
    assert len(result["holdout_actual"]) == 24
    assert len(result["holdout_model_pred"]) == 24
    assert len(result["holdout_persistence_pred"]) == 24
