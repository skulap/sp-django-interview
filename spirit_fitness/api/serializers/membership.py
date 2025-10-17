from django_basemodels_rest import BaseModelSerializer
from rest_framework import serializers

from spirit_fitness.models.club import ClubModel
from spirit_fitness.models.membership import MembershipTypeModel, MembershipModel


class MembershipTypeSerializer(BaseModelSerializer):
    class Meta(BaseModelSerializer.Meta):
        model = MembershipTypeModel
        fields = BaseModelSerializer.Meta.fields + (
            "name",
            "description",
        )


class MembershipSerializer(BaseModelSerializer):
    club_pk = serializers.PrimaryKeyRelatedField(
        queryset=ClubModel.objects.active(),
        source="club",
    )
    type_pk = serializers.PrimaryKeyRelatedField(
        queryset=MembershipTypeModel.objects.active(),
        source="type",
    )

    class Meta(BaseModelSerializer.Meta):
        model = MembershipModel
        fields = BaseModelSerializer.Meta.fields + (
            "club_pk",
            "type_pk",
            "payment_period",
            "is_renewable",
        )
