from django.urls import path

from .views import NearbyFoodTrucksView

urlpatterns = [
    path("food-trucks/nearby/", NearbyFoodTrucksView.as_view(), name="nearby-food-trucks"),
]
