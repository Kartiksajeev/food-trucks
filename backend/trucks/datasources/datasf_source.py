"""
Step 2 data source: fetches food truck data live from the DataSF Socrata API
(the "Mobile Food Facility Permit" dataset, id rqzj-sfat) on every call.

This is the concrete implementation FOOD_TRUCK_DATA_SOURCE now points to.
Nothing outside this file changed to make the switch — services.py and
views.py never knew dummy_source.py existed in the first place.
"""

import logging

import requests
from django.conf import settings

from .base import FoodTruckDataSource, FoodTruckRecord

logger = logging.getLogger(__name__)

DATASF_ENDPOINT = "https://data.sfgov.org/resource/rqzj-sfat.json"
REQUEST_TIMEOUT_SECONDS = 8


class DataSFFoodTruckDataSource(FoodTruckDataSource):
    """Fetches currently-approved food trucks from the live DataSF API."""

    def get_all_trucks(self) -> list[FoodTruckRecord]:
        params = {
            # Only approved trucks with real coordinates — some rows in this
            # dataset have latitude/longitude of "0" for unresolved addresses.
            "$where": "status='APPROVED' AND latitude IS NOT NULL AND latitude != '0'",
            "$limit": 1000,
        }
        headers = {}
        app_token = getattr(settings, "DATASF_APP_TOKEN", "")
        if app_token:
            headers["X-App-Token"] = app_token

        try:
            response = requests.get(
                DATASF_ENDPOINT,
                params=params,
                headers=headers,
                timeout=REQUEST_TIMEOUT_SECONDS,
            )
            response.raise_for_status()
        except requests.RequestException:
            logger.exception("Couldn't reach the DataSF food truck API")
            return []

        raw_records = response.json()
        logger.info("Got %d records back from DataSF", len(raw_records))

        records: list[FoodTruckRecord] = []
        for item in raw_records:
            record = self._parse_record(item)
            if record is not None:
                records.append(record)
        return records

    @staticmethod
    def _parse_record(item: dict) -> FoodTruckRecord | None:
        try:
            latitude = float(item["latitude"])
            longitude = float(item["longitude"])
        except (KeyError, ValueError, TypeError):
            return None

        if latitude == 0.0 and longitude == 0.0:
            return None

        return FoodTruckRecord(
            external_id=str(item.get("objectid", "")),
            name=item.get("applicant", "Unknown vendor"),
            food_items=item.get("fooditems", "Not specified"),
            address=item.get("address", "Address not available"),
            latitude=latitude,
            longitude=longitude,
        )
