from django.urls import path

from user.views import UserCreateView, SuccessView

app_name = "user"

urlpatterns = [
    path("register/", UserCreateView.as_view(), name="create-user"),
    path("register/success/", SuccessView.as_view(), name="register-success")
]