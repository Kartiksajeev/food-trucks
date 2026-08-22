"""Input validation for the nearby-trucks endpoint's query parameters."""

from rest_framework import serializers

DEFAULT_RADIUS_KM = 2.0
MAX_RADIUS_KM = 50.0


class NearbyQueryParamsSerializer(serializers.Serializer):
    lat = serializers.FloatField(min_value=-90.0, max_value=90.0)
    lon = serializers.FloatField(min_value=-180.0, max_value=180.0)
    radius_km = serializers.FloatField(
        required=False,
        default=DEFAULT_RADIUS_KM,
        min_value=0.1,
        max_value=MAX_RADIUS_KM,
    )
