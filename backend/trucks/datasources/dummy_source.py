"""
Step 1 data source: a small hand-written set of realistic San Francisco
food trucks, used so the API, service layer, and frontend can all be built
and tested before we wire up the live DataSF API in Step 2.

Coordinates are real SF locations so the "nearby" logic can be exercised
meaningfully during development.
"""

from .base import FoodTruckDataSource, FoodTruckRecord

_DUMMY_TRUCKS: list[FoodTruckRecord] = [
    FoodTruckRecord(
        external_id="dummy-001",
        name="El Farolito Truck",
        food_items="Burritos: Mexican tacos, quesadillas, burritos",
        address="2779 Mission St",
        latitude=37.7527,
        longitude=-122.4184,
    ),
    FoodTruckRecord(
        external_id="dummy-002",
        name="Curry Up Now",
        food_items="Indian street food: tikka masala, curry bowls, samosas",
        address="659 Valencia St",
        latitude=37.7627,
        longitude=-122.4218,
    ),
    FoodTruckRecord(
        external_id="dummy-003",
        name="Off The Grid Waffles",
        food_items="Belgian waffles, coffee",
        address="2 Marina Blvd",
        latitude=37.8060,
        longitude=-122.4390,
    ),
    FoodTruckRecord(
        external_id="dummy-004",
        name="Senor Sisig",
        food_items="Filipino fusion: sisig burritos, adobo fries",
        address="900 Market St",
        latitude=37.7840,
        longitude=-122.4079,
    ),
    FoodTruckRecord(
        external_id="dummy-005",
        name="The Bacon Bacon Truck",
        food_items="Bacon-everything: BLTs, bacon mac and cheese",
        address="205 Frederick St",
        latitude=37.7644,
        longitude=-122.4487,
    ),
    FoodTruckRecord(
        external_id="dummy-006",
        name="Chairman Bao",
        food_items="Chinese-fusion steamed buns, bao",
        address="1 Ferry Building",
        latitude=37.7955,
        longitude=-122.3937,
    ),
    FoodTruckRecord(
        external_id="dummy-007",
        name="Liba Falafel",
        food_items="Israeli falafel, hummus plates",
        address="1200 Van Ness Ave",
        latitude=37.7869,
        longitude=-122.4212,
    ),
    FoodTruckRecord(
        external_id="dummy-008",
        name="Twirl and Dip",
        food_items="Soft serve ice cream, boba",
        address="401 Kearny St",
        latitude=37.7935,
        longitude=-122.4045,
    ),
]


class DummyFoodTruckDataSource(FoodTruckDataSource):
    """Returns a fixed in-memory list of food trucks. No network calls."""

    def get_all_trucks(self) -> list[FoodTruckRecord]:
        return list(_DUMMY_TRUCKS)
