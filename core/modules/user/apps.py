from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _lazy


class CoreUserAppConfig(AppConfig):
    name = "core.modules.user"
    label = "core_user"
    verbose_name = _lazy("Пользователи")
    default_auto_field = "django.db.models.BigAutoField"
