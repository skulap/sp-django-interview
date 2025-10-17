from rest_framework import serializers

from django_basemodels_rest import BaseModelSerializer
from spirit_fitness.models.city import CityModel
from spirit_fitness.models.club import ClubModel


class ClubSerializer(BaseModelSerializer):
    city_pk = serializers.PrimaryKeyRelatedField(
        queryset=CityModel.objects.active(),
        source='city',
    )

    class Meta(BaseModelSerializer.Meta):
        model = ClubModel
        fields = BaseModelSerializer.Meta.fields + (
            "city_pk",
            "title",
            "is_open",
            "is_franchise",
        )
        writable_fields = BaseModelSerializer.Meta.writable_fields + ("city_pk", "title", "is_open", "is_franchise")

    # TODO:
    #  1. Нужно добавить поле memberships, которое будет содержать все абонементы для клуба
    #  2. Добавить фильтрацию по полям title, is_open, is_franchise
    #  3. Добавить фильтрацию клубов по полям type, payment_period и is_renewable модели membership, т.е. обеспечить поддержку query params membership_type, membership_payment_period, membership_is_renewable
    #  4. Обеспечить возможность комбинации всех фильтров.