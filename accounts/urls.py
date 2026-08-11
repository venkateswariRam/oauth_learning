from django.urls import path
from .views import google_login,HelloAPIView
from .views import ProfileAPIView
from .views import RegisterAPIView
from .views import UserListAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("login/", google_login, name="google_login"),
    path("hello/", HelloAPIView.as_view()),
    path("profile/", ProfileAPIView.as_view(), name="profile"),
    path("register/", RegisterAPIView.as_view(), name="register"),
    path("users/", UserListAPIView.as_view(), name="users"),
]