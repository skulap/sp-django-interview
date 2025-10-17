from django.db import models
from django.utils.translation import gettext_lazy as _lazy


class Period(models.TextChoices):
    DAY = "DAY", _lazy("День")
    WEEK = "WEEK", _lazy("Неделя")
    MONTH = "MONTH", _lazy("Месяц")
    YEAR = "YEAR", _lazy("Год")
