import pytest

from geo_utils import (
    angular_diff,
    bearing_deg,
    bbox_from_point,
    compass_label,
    haversine_km,
    is_upwind,
)


def test_haversine_same_point_is_zero():
    assert haversine_km(28.6139, 77.2090, 28.6139, 77.2090) == pytest.approx(0.0)


def test_haversine_one_degree_of_latitude_is_about_111_km():
    distance = haversine_km(0.0, 0.0, 1.0, 0.0)
    assert distance == pytest.approx(111.19, abs=0.1)


@pytest.mark.parametrize(
    ("destination", "expected"),
    [((1.0, 0.0), 0.0), ((0.0, 1.0), 90.0), ((-1.0, 0.0), 180.0), ((0.0, -1.0), 270.0)],
)
def test_bearing_cardinal_directions(destination, expected):
    assert bearing_deg(0.0, 0.0, *destination) == pytest.approx(expected)


def test_angular_difference_handles_compass_wraparound():
    assert angular_diff(350, 10) == pytest.approx(20)
    assert angular_diff(10, 350) == pytest.approx(20)


@pytest.mark.parametrize(
    ("degrees", "expected"),
    [(0, "N"), (90, "E"), (180, "S"), (270, "W"), (360, "N")],
)
def test_compass_label(degrees, expected):
    assert compass_label(degrees) == expected


def test_bbox_from_point_returns_south_west_north_east():
    south, west, north, east = bbox_from_point(0.0, 0.0, 1_000)
    assert south < 0 < north
    assert west < 0 < east
    assert (north - south) == pytest.approx(2 * 1_000 / 111_320)


def test_is_upwind_respects_angular_tolerance_and_wraparound():
    assert is_upwind(350, 10, tolerance_deg=20)
    assert is_upwind(90, 130, tolerance_deg=40)
    assert not is_upwind(90, 150, tolerance_deg=40)
