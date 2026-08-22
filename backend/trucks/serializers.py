from rest_framework import serializers


class NearbyTruckSerializer(serializers.Serializer):
    """Read-only serializer for NearbyTruck dataclass instances."""

    external_id = serializers.CharField()
    name = serializers.CharField()
    food_items = serializers.CharField()
    address = serializers.CharField()
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    distance_km = serializers.FloatField()
