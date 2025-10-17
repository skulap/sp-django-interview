from django.urls import include, path

app_name = "api"

urlpatterns = [
    path("core/", include("core.api.urls", namespace="core_module")),
    path("spirit-fitness/", include("spirit_fitness.api.urls", namespace="spirit_fitness_module")),
]
