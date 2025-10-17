from django.db import models

from django.utils.translation import gettext_lazy as _lazy

from django_basemodels.models import BaseModel


class CityModel(BaseModel):
    class Meta:
        verbose_name = _lazy("Город")
        verbose_name_plural = _lazy("Города")
        indexes = [
            models.Index(fields=["title"]),
        ]

    def __str__(self):
        return _lazy('Город "%s"') % self.title

    title = models.CharField(
        max_length=100, blank=False, null=False, verbose_name=_lazy("Заголовок")
    )
