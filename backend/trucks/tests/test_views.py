import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api_client():
    return APIClient()


def test_nearby_endpoint_returns_200_and_results(api_client):
    response = api_client.get(
        "/api/food-trucks/nearby/",
        {"lat": 37.7527, "lon": -122.4184, "radius_km": 1},
    )

    assert response.status_code == 200
    body = response.json()
    assert "count" in body
    assert "results" in body
    assert body["count"] == len(body["results"])
    if body["results"]:
        first = body["results"][0]
        assert {"external_id", "name", "food_items", "address", "latitude", "longitude", "distance_km"} <= first.keys()


def test_nearby_endpoint_defaults_radius_when_omitted(api_client):
    response = api_client.get("/api/food-trucks/nearby/", {"lat": 37.7749, "lon": -122.4194})
    assert response.status_code == 200


def test_nearby_endpoint_rejects_missing_lat(api_client):
    response = api_client.get("/api/food-trucks/nearby/", {"lon": -122.4194})
    assert response.status_code == 400


def test_nearby_endpoint_rejects_out_of_range_lat(api_client):
    response = api_client.get("/api/food-trucks/nearby/", {"lat": 999, "lon": -122.4194})
    assert response.status_code == 400
