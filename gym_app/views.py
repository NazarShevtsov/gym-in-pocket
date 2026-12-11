from http.client import HTTPResponse
from multiprocessing import context

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic

from gym_app.models import Exercise, ExerciseCategory
from gym_app.forms import ExerciseForm


# Create your views here.
def index(request) -> HTTPResponse:
    context = {}
    return render(request, "gym_app/index.html", context=context)


class ExerciseCategoryCreateView(LoginRequiredMixin, generic.CreateView):
    model = ExerciseCategory
    fields = "__all__"
    template_name = "gym_app/exercise_category_form.html"
    success_url = reverse_lazy("gym-app:exercise-category-list")


class ExerciseCategoryListView(LoginRequiredMixin, generic.ListView):
    model = ExerciseCategory
    template_name = "gym_app/exercise_category_list.html"


class ExerciseCreateView(LoginRequiredMixin, generic.CreateView):
    model = Exercise
    form_class = ExerciseForm
    success_url = reverse_lazy("gym-app:exercise-list")


class ExerciseListView(LoginRequiredMixin, generic.ListView):
    model = Exercise


class ExerciseUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Exercise
    form_class = ExerciseForm
    success_url = reverse_lazy("gym-app:exercise-list")


class ExerciseDetailView(LoginRequiredMixin, generic.DetailView):
    model = Exercise
    template_name = "gym_app/exercise_detail.html"
