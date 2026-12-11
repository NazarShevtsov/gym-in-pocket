from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin

from gym_app.models import Exercise, ExerciseCategory
from gym_app.forms import ExerciseForm

class ExerciseCategoryCreateView(LoginRequiredMixin, generic.CreateView):
    model = ExerciseCategory
    fields = "__all__"
    template_name = "gym_app/exercises/exercise_category_form.html"
    success_url = reverse_lazy("gym-app:exercise-category-list")


class ExerciseCategoryListView(LoginRequiredMixin, generic.ListView):
    model = ExerciseCategory
    template_name = "gym_app/exercises/exercise_category_list.html"


class ExerciseCreateView(LoginRequiredMixin, generic.CreateView):
    model = Exercise
    form_class = ExerciseForm
    success_url = reverse_lazy("gym-app:exercise-list")
    template_name = "gym_app/exercises/exercise_form.html"


class ExerciseListView(LoginRequiredMixin, generic.ListView):
    model = Exercise
    template_name = "gym_app/exercises/exercise_list.html"


class ExerciseUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Exercise
    form_class = ExerciseForm
    success_url = reverse_lazy("gym-app:exercise-list")
    template_name = "gym_app/exercises/exercise_form.html"


class ExerciseDetailView(LoginRequiredMixin, generic.DetailView):
    model = Exercise
    template_name = "gym_app/exercises/exercise_detail.html"