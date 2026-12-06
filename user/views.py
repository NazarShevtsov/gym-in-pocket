from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, models
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic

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

class SuccessView(generic.TemplateView):
    template_name = "registration/user_create_success.html"


class UserProfileDetailView(LoginRequiredMixin, generic.TemplateView):
    template_name = "user_profile/me.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["profile"] = self.request.user.profile

        return context


class UserProfileUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = UserProfile
    fields = "__all__"
    template_name = "user_profile/edit_profile.html"
    success_url = reverse_lazy("user:user-profile-detail")

    def get_object(self, queryset=None):
        return self.request.user.profile