import math

import pytest

from models.dispersion import (
    estimate_emission_rate,
    ground_level_concentration,
    stability_class_from_wind,
)


@pytest.mark.parametrize(
    ("wind_speed", "is_daytime", "expected"),
    [
        (1.0, True, "A"),
        (2.5, True, "B"),
        (4.0, True, "C"),
        (6.0, True, "D"),
        (1.0, False, "F"),
        (2.5, False, "E"),
        (4.0, False, "D"),
    ],
)
def test_stability_class_from_wind(wind_speed, is_daytime, expected):
    assert stability_class_from_wind(wind_speed, is_daytime) == expected


def test_ground_level_concentration_is_zero_for_nonpositive_distances():
    result = ground_level_concentration(
        Q_g_s=1.0,
        wind_speed_ms=3.0,
        stability_class="D",
        stack_height_m=20.0,
        distances_m=[-100, 0],
    )
    assert result == [0.0, 0.0]


def test_ground_level_concentration_returns_finite_nonnegative_values():
    result = ground_level_concentration(
        Q_g_s=1.0,
        wind_speed_ms=3.0,
        stability_class="D",
        stack_height_m=20.0,
        distances_m=[100, 500, 1_000],
    )
    assert len(result) == 3
    assert all(math.isfinite(value) and value >= 0 for value in result)


def test_ground_level_concentration_handles_calm_wind_without_division_by_zero():
    result = ground_level_concentration(
        Q_g_s=1.0,
        wind_speed_ms=0.0,
        stability_class="D",
        stack_height_m=10.0,
        distances_m=[250],
    )
    assert len(result) == 1
    assert math.isfinite(result[0])
    assert result[0] >= 0


def test_estimate_emission_rate_has_minimum_floor():
    assert estimate_emission_rate(0, 0, 100) == pytest.approx(0.05)


def test_estimate_emission_rate_uses_site_counts_and_aqi_intensity():
    # (0.4 * 2 industrial + 0.15 * 4 construction) * (100 / 150)
    assert estimate_emission_rate(2, 4, 100) == pytest.approx(0.933)
