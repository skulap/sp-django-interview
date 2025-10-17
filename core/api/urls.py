from django.urls import include, path

app_name = "core_module"

urlpatterns = [
    path("users/", include("core.modules.user.api.urls", namespace="core_user_module")),
]
