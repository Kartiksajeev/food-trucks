"""
Business logic layer. Knows nothing about HTTP or Django REST Framework —
it just takes coordinates and returns nearby trucks sorted by distance.
Kept separate from views.py so it's independently unit-testable and so the
same logic could be reused (e.g. from a management command) without going
through the API.
"""

from dataclasses import dataclass
from math import asin, cos, radians, sin, sqrt

from django.conf import settings

from .datasources.base import FoodTruckDataSource, FoodTruckRecord

EARTH_RADIUS_KM = 6371.0


@dataclass(frozen=True)
class NearbyTruck:
    """A food truck record enriched with its distance from the query point."""

    external_id: str
    name: str
    food_items: str
    address: str
    latitude: float
    longitude: float
    distance_km: float


def haversine_distance_km(
    lat1: float, lon1: float, lat2: float, lon2: float
) -> float:
    """Great-circle distance between two lat/lon points, in kilometers."""
    lat1_r, lon1_r, lat2_r, lon2_r = map(radians, (lat1, lon1, lat2, lon2))
    dlat = lat2_r - lat1_r
    dlon = lon2_r - lon1_r
    a = sin(dlat / 2) ** 2 + cos(lat1_r) * cos(lat2_r) * sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * asin(sqrt(a))


class NearbyTrucksService:
    """Finds food trucks near a given point, closest first."""

    def __init__(self, data_source: FoodTruckDataSource):
        self._data_source = data_source

    def find_nearby(
        self, latitude: float, longitude: float, radius_km: float
    ) -> list[NearbyTruck]:
        results: list[NearbyTruck] = []
        for truck in self._data_source.get_all_trucks():
            distance = haversine_distance_km(
                latitude, longitude, truck.latitude, truck.longitude
            )
            if distance <= radius_km:
                results.append(self._to_nearby_truck(truck, distance))
        results.sort(key=lambda t: t.distance_km)
        return results

    @staticmethod
    def _to_nearby_truck(
        truck: FoodTruckRecord, distance_km: float
    ) -> NearbyTruck:
        return NearbyTruck(
            external_id=truck.external_id,
            name=truck.name,
            food_items=truck.food_items,
            address=truck.address,
            latitude=truck.latitude,
            longitude=truck.longitude,
            distance_km=round(distance_km, 3),
        )


def get_default_service() -> NearbyTrucksService:
    """
    Builds the service with whichever data source is configured.
    This is the single place Step 2 will touch to switch from dummy data
    to the live DataSF client (via settings.FOOD_TRUCK_DATA_SOURCE).
    """
    from django.utils.module_loading import import_string

    data_source_cls = import_string(settings.FOOD_TRUCK_DATA_SOURCE)
    return NearbyTrucksService(data_source=data_source_cls())
