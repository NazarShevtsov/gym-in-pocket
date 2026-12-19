from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin

from gym_app.models import Exercise, ExerciseCategory, ExerciseLog, TrainingSession, TrainingExercise
from gym_app.forms import ExerciseForm, ExerciseLogForm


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


class ExerciseLogCreateView(LoginRequiredMixin, generic.CreateView):
    model = ExerciseLog
    form_class = ExerciseLogForm
    template_name = "gym_app/exercises/exercise_log_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.session = get_object_or_404(
            TrainingSession,
            pk=kwargs["session_pk"],
            user=request.user
        )

        self.training_exercise = get_object_or_404(
            TrainingExercise,
            pk=kwargs["training_exercise_pk"],
            training=self.session.training
        )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.training_session = self.session
        form.instance.exercise = self.training_exercise.exercise
        form.instance.order = self.training_exercise.order

        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            "gym-app:training-session-exercise-log-detail",
            kwargs={"pk": self.object.pk}
        )


class ExerciseLogDetailView(LoginRequiredMixin, generic.DetailView):
    model = ExerciseLog
    template_name = "gym_app/exercises/exercise_log_detail.html"