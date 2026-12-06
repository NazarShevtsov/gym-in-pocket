from django.contrib.auth import get_user_model
from django.db import transaction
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