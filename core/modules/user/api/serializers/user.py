from rest_framework import serializers
from core.modules.user.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "first_name",
            "last_name",
            "username",
        )
        read_only_fields = (
            "id",
            "first_name",
            "last_name",
            "username",
        )
