from django.urls import path

from .views import AccountsLoginView, AccountsLogoutView, profile_view, register_view

app_name = "accounts"

urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/", AccountsLoginView.as_view(), name="login"),
    path("logout/", AccountsLogoutView.as_view(), name="logout"),
    path("profile/", profile_view, name="profile"),
]
