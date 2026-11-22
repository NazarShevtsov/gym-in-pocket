from http.client import HTTPResponse

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views import generic

from gym_app.models import Exercise
from gym_app.forms import ExerciseForm


# Create your views here.
def index(request) -> HTTPResponse:
    pass


class ExerciseCreateView(LoginRequiredMixin, generic.CreateView):
    model = Exercise
    form_class = ExerciseForm


class ExerciseListView(LoginRequiredMixin, generic.ListView):
    model = Exercise