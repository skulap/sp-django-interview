from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _lazy


class SpiritFitnessAppConfig(AppConfig):
    name = "spirit_fitness"
    label = "spirit_fitness"
    verbose_name = _lazy("Модуль Spirit. Fitness")
    default_auto_field = "django.db.models.BigAutoField"
