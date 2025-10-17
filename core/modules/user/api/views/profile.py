from rest_framework.generics import RetrieveUpdateDestroyAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticated

from core.modules.user.api.serializers.profile import ProfileSerializer
from core.modules.user.models import User


class ProfileAPIView(CreateAPIView, RetrieveUpdateDestroyAPIView):
    serializer_class = ProfileSerializer
    queryset = User.objects.filter(is_active=True)
    permission_classes = (IsAuthenticated,)

