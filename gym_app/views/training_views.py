from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views import generic

from gym_app.forms import TrainingPlanForm
from gym_app.models import TrainingExercise, TrainingPlan, Training


class TrainingPlanCreateView(LoginRequiredMixin, generic.CreateView):
    model = TrainingPlan
    form_class = TrainingPlanForm
    success_url = reverse_lazy("gym-app:training-plan-list")
    template_name = "gym_app/training/trainingplan_form.html"

    def form_valid(self, form):
        form.instance.user =self.request.user
        return super().form_valid(form)


class TrainingPlanListView(LoginRequiredMixin, generic.ListView):
    model = TrainingPlan
    template_name = "gym_app/training/trainingplan_list.html"


class TrainingPlanUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = TrainingPlan
    form_class = TrainingPlanForm
    success_url = reverse_lazy("gym-app:training-plan-list")
    template_name = "gym_app/training/trainingplan_form.html"


class TrainingPlanDetailView(LoginRequiredMixin, generic.DetailView):
    model = TrainingPlan
    template_name = "gym_app/training/trainingplan_detail.html"


class TrainingPlanDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = TrainingPlan
    template_name = "gym_app/training/trainingplan_delete.html"
    success_url = reverse_lazy("gym-app:training-plan-list")


class TrainingCreateView(LoginRequiredMixin, generic.CreateView):
    model = Training
    fields = ("name",)
    success_url = reverse_lazy("gym-app:trainings-list")
    template_name = "gym_app/training/training_form.html"


class TrainingListView(LoginRequiredMixin, generic.ListView):
    model = Training
    template_name = "gym_app/training/training_list.html"