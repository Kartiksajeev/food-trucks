from unittest.mock import Mock, patch

import requests

from trucks.datasources.datasf_source import DataSFFoodTruckDataSource

SAMPLE_RESPONSE = [
    {
        "objectid": "1996711",
        "applicant": "Senor Sisig",
        "fooditems": "Filipino fusion food: tacos: burritos",
        "address": "120 02ND ST",
        "latitude": "37.7875",
        "longitude": "-122.3995",
    },
    {
        # Missing coordinates entirely — should be skipped, not crash.
        "objectid": "1738247",
        "applicant": "Zuri Food Facilities",
        "fooditems": "Peruvian Food",
        "address": "1601 MARIPOSA ST",
        "latitude": "0",
        "longitude": "0",
    },
    {
        # Missing fooditems key — should fall back to a default, not crash.
        "objectid": "1857044",
        "applicant": "Plaza Garibaldy",
        "address": "1401 FOLSOM ST",
        "latitude": "37.7725",
        "longitude": "-122.4128",
    },
]


@patch("trucks.datasources.datasf_source.requests.get")
def test_get_all_trucks_parses_valid_records(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = SAMPLE_RESPONSE
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    source = DataSFFoodTruckDataSource()
    trucks = source.get_all_trucks()

    # The zero-coordinate record should be dropped.
    assert len(trucks) == 2
    names = {t.name for t in trucks}
    assert names == {"Senor Sisig", "Plaza Garibaldy"}


@patch("trucks.datasources.datasf_source.requests.get")
def test_get_all_trucks_defaults_missing_food_items(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = SAMPLE_RESPONSE
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    source = DataSFFoodTruckDataSource()
    trucks = source.get_all_trucks()

    garibaldy = next(t for t in trucks if t.name == "Plaza Garibaldy")
    assert garibaldy.food_items == "Not specified"


@patch("trucks.datasources.datasf_source.requests.get")
def test_get_all_trucks_returns_empty_list_on_request_failure(mock_get):
    mock_get.side_effect = requests.ConnectionError("network unreachable")

    source = DataSFFoodTruckDataSource()
    trucks = source.get_all_trucks()

    assert trucks == []
