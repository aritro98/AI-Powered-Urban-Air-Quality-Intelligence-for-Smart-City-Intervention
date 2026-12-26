import pytest

import cities


def test_expected_cities_are_registered():
    assert set(cities.CITIES) == {"delhi", "mumbai", "kolkata", "bengaluru", "chennai"}


def test_each_city_has_ten_zones():
    for city_id, city in cities.CITIES.items():
        assert len(city["zones"]) == 10, city_id


def test_all_zone_coordinates_are_valid_latitude_and_longitude():
    for city_id, city in cities.CITIES.items():
        for zone, (latitude, longitude) in city["zones"].items():
            assert -90 <= latitude <= 90, (city_id, zone, latitude)
            assert -180 <= longitude <= 180, (city_id, zone, longitude)


def test_zone_coords_returns_expected_coordinates():
    assert cities.zone_coords("delhi", "Anand Vihar") == pytest.approx((28.6469, 77.3151))


def test_zone_coords_raises_for_unknown_city_or_zone():
    with pytest.raises(KeyError):
        cities.zone_coords("unknown-city", "Unknown Zone")
    with pytest.raises(KeyError):
        cities.zone_coords("delhi", "Unknown Zone")
