from django.urls import path

from user.views import UserCreateView, SuccessView, UserProfileDetailView, UserProfileUpdateView

app_name = "user"

urlpatterns = [
    path("register/", UserCreateView.as_view(), name="create-user"),
    path("register/success/", SuccessView.as_view(), name="register-success"),
    path("user_profile/", UserProfileDetailView.as_view(), name="user-profile-detail"),
    path("user_profile/update/", UserProfileUpdateView.as_view(), name="user-profile-update")
]