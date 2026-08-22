import logging

from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from .api_params import NearbyQueryParamsSerializer
from .serializers import NearbyTruckSerializer
from .services import get_default_service

logger = logging.getLogger(__name__)


class NearbyFoodTrucksView(APIView):
    """
    GET /api/food-trucks/nearby/?lat=<float>&lon=<float>&radius_km=<float>

    Returns food trucks within radius_km of (lat, lon), closest first.
    radius_km defaults to 2.0 if not supplied.
    """

    def get(self, request: Request) -> Response:
        params = NearbyQueryParamsSerializer(data=request.query_params)
        params.is_valid(raise_exception=True)
        lat = params.validated_data["lat"]
        lon = params.validated_data["lon"]
        radius_km = params.validated_data["radius_km"]

        logger.info(
            "Searching for food trucks near (%.4f, %.4f) within %.1f km",
            lat, lon, radius_km,
        )

        service = get_default_service()
        trucks = service.find_nearby(latitude=lat, longitude=lon, radius_km=radius_km)

        logger.info("Found %d food trucks nearby", len(trucks))

        serializer = NearbyTruckSerializer(trucks, many=True)
        return Response({"count": len(trucks), "results": serializer.data})
