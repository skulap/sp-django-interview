from django.db import models

from django.utils.translation import gettext_lazy as _lazy

from django_basemodels.models import BaseModel

from spirit_fitness.enums.period import Period


class MembershipTypeModel(BaseModel):
    class Meta:
        verbose_name = _lazy("Тип членства")
        verbose_name_plural = _lazy("Типы членства")
        indexes = [
            models.Index(fields=["name"]),
        ]

    def __str__(self):
        return _lazy('Тип членства "%s"') % self.name

    name = models.CharField(
        max_length=100, blank=False, null=False, verbose_name=_lazy("Название")
    )
    description = models.TextField(
        blank=True, null=True, verbose_name=_lazy("Описание")
    )
    clubs = models.ManyToManyField(
        "spirit_fitness.ClubModel",
        through="spirit_fitness.MembershipModel",
        verbose_name=_lazy("Клубы")
    )


class MembershipModel(BaseModel):
    class Meta:
        verbose_name = _lazy("Членство")
        verbose_name_plural = _lazy("Членства")

    club = models.ForeignKey(
        "spirit_fitness.ClubModel",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        related_name="memberships",
        verbose_name=_lazy("Клуб"),
    )
    type = models.ForeignKey(
        "spirit_fitness.MembershipTypeModel",
        on_delete=models.CASCADE,
        null=False,
        blank=False,
        related_name="memberships",
        verbose_name=_lazy("Тип членства"),
    )
    payment_period = models.CharField(
        choices=Period.choices,
        max_length=10,
        null=False,
        blank=False,
        verbose_name=_lazy("Период оплаты"),
    )
    is_renewable = models.BooleanField(
        null=False, blank=False, verbose_name=_lazy("Продлеваемый")
    )