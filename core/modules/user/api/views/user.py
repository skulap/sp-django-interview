from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ReadOnlyModelViewSet

from core.modules.user.api.serializers.user import UserSerializer
from core.modules.user.models import User


class UserAPIView(ReadOnlyModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.filter(is_active=True)
    permission_classes = (AllowAny,)

    filter_backends = [
        filters.OrderingFilter,
        filters.SearchFilter,
        DjangoFilterBackend
    ]
    filterset_fields = [
        "first_name",
        "last_name",
        "username"
    ]
    ordering_fields = [
        "created_at",
        "updated_at",
        "id",
        "first_name",
        "last_name",
        "username",
    ]
    search_fields = [
        "first_name",
        "last_name",
        "username",
    ]
