from django_basemodels_rest import BaseModelSerializer

from spirit_fitness.models.city import CityModel


class CitySerializer(BaseModelSerializer):
    class Meta(BaseModelSerializer.Meta):
        model = CityModel
        fields = BaseModelSerializer.Meta.fields + ("title",)
        writable_fields = BaseModelSerializer.Meta.writable_fields + ("title",)
