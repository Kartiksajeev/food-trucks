import pytest

from trucks.datasources.dummy_source import DummyFoodTruckDataSource
from trucks.services import NearbyTrucksService, haversine_distance_km


def test_haversine_distance_zero_for_same_point():
    assert haversine_distance_km(37.7749, -122.4194, 37.7749, -122.4194) == 0.0


def test_haversine_distance_known_pair():
    # SF Ferry Building to Golden Gate Bridge, roughly ~7.5km apart
    distance = haversine_distance_km(37.7955, -122.3937, 37.8199, -122.4783)
    assert 6.5 < distance < 8.5


def test_find_nearby_returns_only_trucks_within_radius():
    service = NearbyTrucksService(data_source=DummyFoodTruckDataSource())
    # Point right at one of the dummy trucks (El Farolito Truck)
    results = service.find_nearby(latitude=37.7527, longitude=-122.4184, radius_km=0.5)

    assert len(results) >= 1
    assert all(r.distance_km <= 0.5 for r in results)
    assert results[0].name == "El Farolito Truck"


def test_find_nearby_returns_empty_for_tiny_radius_far_from_everything():
    service = NearbyTrucksService(data_source=DummyFoodTruckDataSource())
    # Middle of the Pacific Ocean
    results = service.find_nearby(latitude=0.0, longitude=-140.0, radius_km=1.0)
    assert results == []


def test_find_nearby_results_sorted_closest_first():
    service = NearbyTrucksService(data_source=DummyFoodTruckDataSource())
    results = service.find_nearby(latitude=37.7749, longitude=-122.4194, radius_km=50)
    distances = [r.distance_km for r in results]
    assert distances == sorted(distances)
