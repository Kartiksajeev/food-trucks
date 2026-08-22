"""
Abstract contract for anything that can supply food truck records.

The rest of the app (services, views) only ever depends on this interface,
never on a concrete implementation. That's what lets us develop against
DummyFoodTruckDataSource now and swap in DataSFFoodTruckDataSource later
(Step 2) by changing one line in settings, with zero changes to business
logic or the API layer.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class FoodTruckRecord:
    """Plain data shape every data source must return, regardless of origin."""

    external_id: str
    name: str
    food_items: str
    address: str
    latitude: float
    longitude: float


class FoodTruckDataSource(ABC):
    """Anything that can return the current set of known food trucks."""

    @abstractmethod
    def get_all_trucks(self) -> list[FoodTruckRecord]:
        """Return every currently known food truck record."""
        raise NotImplementedError
