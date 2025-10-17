from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ReadOnlyModelViewSet

from spirit_fitness.api.serializers.city import CitySerializer
from spirit_fitness.models import CityModel


class CityViewSet(ReadOnlyModelViewSet):
    queryset = CityModel.objects.active()
    permission_classes = (AllowAny,)
    serializer_class = CitySerializer
