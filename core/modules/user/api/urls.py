from django.urls import path
from rest_framework.routers import DefaultRouter

from core.modules.user.api.views.profile import ProfileAPIView
from core.modules.user.api.views.user import UserAPIView

app_name = "core_user_module"
urlpatterns = [
    path("profile/", ProfileAPIView.as_view(), name="profile"),
]

router = DefaultRouter()
router.register("", UserAPIView, basename="user")

urlpatterns += router.urls
