from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views

from user.views import UserCreateView, SuccessView, UserProfileDetailView, UserProfileUpdateView, UserListView, \
    AdminPasswordResetView

app_name = "user"

urlpatterns = [
    path("register/", UserCreateView.as_view(), name="create-user"),
    path("register/success/", SuccessView.as_view(), name="register-success"),
    path("user_profile/", UserProfileDetailView.as_view(), name="user-profile-detail"),
    path("user_profile/update/", UserProfileUpdateView.as_view(), name="user-profile-update"),
    path("user-list/", UserListView.as_view(), name="user-list"),
    path(
            "user-list/<int:pk>/password-reset/",
            AdminPasswordResetView.as_view(),
            name="admin-password-reset"
    ),

    # Resetowanie hasła
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="registration/password_reset_form.html",
            email_template_name="registration/password_reset_email.txt",
            html_email_template_name="registration/password_reset_email.html",
            subject_template_name="registration/password_reset_subject.txt",
            success_url=reverse_lazy("user:password_reset_done"),
        ),
        name="password_reset"
    ),

    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="registration/password_reset_done.html"
        ),
        name="password_reset_done"
    ),

    path(
        "password-reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="registration/password_reset_confirm.html",
            success_url=reverse_lazy("user:password_reset_complete"),
        ),
        name="password_reset_confirm"
    ),

    path(
        "password-reset/complete/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="registration/password_reset_complete.html"
        ),
        name="password_reset_complete"
    ),
]