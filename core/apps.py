from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _lazy


class CoreAppConfig(AppConfig):
    name = "core"
    label = "core"
    verbose_name = _lazy("Ядро")
    default_auto_field = "django.db.models.BigAutoField"
