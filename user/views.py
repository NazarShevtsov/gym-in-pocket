from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views import generic, View

from user.forms import CustomerCreationForm
from user.models import UserProfile

User = get_user_model()

# Create your views here.
class UserCreateView(generic.CreateView):
    model = User
    form_class = CustomerCreationForm
    template_name = "registration/user_create.html"
    success_url = reverse_lazy("user:register-success")

    @transaction.atomic
    def form_valid(self, form):
        response = super().form_valid(form)

        UserProfile.objects.create(user=self.object)

        return response


class UserListView(LoginRequiredMixin, generic.ListView):
    model = User
    template_name = "user/user_list.html"

class SuccessView(generic.TemplateView):
    template_name = "registration/user_create_success.html"


class UserProfileDetailView(LoginRequiredMixin, generic.TemplateView):
    template_name = "user/user_profile/me.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["profile"] = self.request.user.profile

        return context


class UserProfileUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = UserProfile
    fields = "__all__"
    template_name = "user/user_profile/edit_profile.html"
    success_url = reverse_lazy("user:user-profile-detail")

    def get_object(self, queryset=None):
        return self.request.user.profile


@method_decorator(
    user_passes_test(lambda user: user.is_staff),
    name="dispatch"
)
class AdminPasswordResetView(View):

    def post(self, request, *args, **kwargs):
        user = get_object_or_404(
            User,
            pk=kwargs["pk"]
        )

        if user.pk == request.user.pk:
            messages.error(
                request,
                "Nie możesz wysłać linku wysłania hasła do siebie"
            )
            return redirect("user:user-list")

        if not user.email:
            messages.error(
                request,
                "Użytkownik nie posiada adresu email"
            )
            return redirect("user:user-list")

        reset_form = PasswordResetForm(
            data={"email": user.email}
        )

        if reset_form.is_valid():
            reset_form.save(
                request=request,
                use_https=request.is_secure(),
                email_template_name="registration/password_reset_email.txt",
                html_email_template_name="registration/password_reset_email.html",
                subject_template_name="registration/password_reset_subject.txt",
            )

            messages.success(
                request,
                f"Wysłano link do resetowania hasła do {user.username}"
            )
        return redirect("user:user-list")