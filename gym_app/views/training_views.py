from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views import generic

from gym_app.forms import TrainingPlanForm, TrainingForm
from gym_app.models import TrainingExercise, TrainingPlan, Training


class TrainingPlanCreateView(LoginRequiredMixin, generic.CreateView):
    model = TrainingPlan
    form_class = TrainingPlanForm
    success_url = reverse_lazy("gym-app:training-plan-list")
    template_name = "gym_app/training/training_plan_form.html"

    def form_valid(self, form):
        form.instance.user =self.request.user
        return super().form_valid(form)


class TrainingPlanListView(LoginRequiredMixin, generic.ListView):
    model = TrainingPlan
    template_name = "gym_app/training/training_plan_list.html"


class TrainingPlanUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = TrainingPlan
    form_class = TrainingPlanForm
    success_url = reverse_lazy("gym-app:training-plan-list")
    template_name = "gym_app/training/training_plan_form.html"


class TrainingPlanDetailView(LoginRequiredMixin, generic.DetailView):
    model = TrainingPlan
    template_name = "gym_app/training/training_plan_detail.html"


class TrainingPlanDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = TrainingPlan
    template_name = "gym_app/training/training_plan_delete.html"
    success_url = reverse_lazy("gym-app:training-plan-list")


class TrainingCreateView(LoginRequiredMixin, generic.CreateView):
    model = Training
    form_class = TrainingForm
    success_url = reverse_lazy("gym-app:training-list")
    template_name = "gym_app/training/training_form.html"


class TrainingListView(LoginRequiredMixin, generic.ListView):
    model = Training
    template_name = "gym_app/training/training_list.html"


class TrainingDetailView(LoginRequiredMixin, generic.DetailView):
    model = Training
    template_name = "gym_app/training/training_detail.html"


"""class TrainingUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Training
    success_url = reverse_lazy("gym-app:training-list")
    template_name = "gym_app/training/training_form.html"""


class TrainingExerciseCreateView(LoginRequiredMixin, generic.CreateView):
    model = TrainingExercise
    fields = "__all__"
    success_url = reverse_lazy("gym-app:training-exercise-list")
    template_name = "gym_app/training/training_exercise_form.html"


class TrainingExerciseListView(LoginRequiredMixin, generic.ListView):
    model = TrainingExercise
    template_name = "gym_app/training/training_exercise_list.html"


class TrainingExerciseDetailView(LoginRequiredMixin, generic.DetailView):
    model = TrainingExercise
    template_name = "gym_app/training/training_exercise_detail.html"


class TrainingExerciseUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = TrainingExercise
    fields = "__all__"
    success_url = reverse_lazy("gym-app:training-exercise-list")
    template_name = "gym_app/training/training_exercise_form.html"


class TrainingExerciseDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = TrainingExercise
    success_url = reverse_lazy("gym-app:training-exercise-list")
    template_name = "gym_app/training/training_exercise_delete.html"