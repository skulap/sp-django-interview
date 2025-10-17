from rest_framework.routers import DefaultRouter

from spirit_fitness.api.views.city import CityViewSet
from spirit_fitness.api.views.club import ClubViewSet

app_name = "spirit_fitness_module"
urlpatterns = []

router = DefaultRouter()
router.register("cities", CityViewSet, basename="city")
router.register("clubs", ClubViewSet, basename="club")

urlpatterns += router.urls
