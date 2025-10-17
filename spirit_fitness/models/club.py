from django.db import models

from django.utils.translation import gettext_lazy as _lazy

from django_basemodels.models import BaseModel


class ClubModel(BaseModel):
    class Meta:
        verbose_name = _lazy("Клуб")
        verbose_name_plural = _lazy("Клубы")
        indexes = [
            models.Index(fields=["title"]),
        ]

    def __str__(self):
        return _lazy('Клуб "%s" | %s') % (self.title, self.city)

    city = models.ForeignKey(
        "spirit_fitness.CityModel",
        on_delete=models.PROTECT,
        verbose_name=_lazy("Город"),
        null=False,
        blank=False,
    )
    title = models.CharField(
        max_length=100, blank=False, null=False, verbose_name=_lazy("Заголовок")
    )
    is_open = models.BooleanField(
        default=False, null=False, blank=False, verbose_name=_lazy("Открыт")
    )
    is_franchise = models.BooleanField(
        default=False, null=False, blank=False, verbose_name=_lazy("Франшиза")
    )
    membership_types = models.ManyToManyField(
        "spirit_fitness.MembershipTypeModel",
        through="spirit_fitness.MembershipModel",
        verbose_name=_lazy("Типы членства"),
    )
