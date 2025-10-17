from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ReadOnlyModelViewSet

from spirit_fitness.api.serializers.club import ClubSerializer
from spirit_fitness.models import ClubModel


class ClubViewSet(ReadOnlyModelViewSet):
    queryset = ClubModel.objects.active()
    permission_classes = (AllowAny,)
    serializer_class = ClubSerializer
