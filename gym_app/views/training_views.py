from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Max
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views import generic

from gym_app.forms import TrainingPlanForm, TrainingExerciseForm, TrainingSessionForm
from gym_app.models import TrainingExercise, TrainingPlan, Training, TrainingSession, TrainingSchedule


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
    fields = ("name",)
    template_name = "gym_app/training/training_form.html"

    def get_success_url(self):
        return reverse(
            "gym-app:training-detail",
            kwargs={"pk": self.object.pk}
        )


class TrainingListView(LoginRequiredMixin, generic.ListView):
    model = Training
    template_name = "gym_app/training/training_list.html"


class TrainingDetailView(LoginRequiredMixin, generic.DetailView):
    model = Training
    template_name = "gym_app/training/training_detail.html"


class TrainingUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Training
    fields = ("name",)
    success_url = reverse_lazy("gym-app:training-list")
    template_name = "gym_app/training/training_form.html"


class TrainingExerciseCreateView(LoginRequiredMixin, generic.CreateView):
    model = TrainingExercise
    form_class = TrainingExerciseForm
    template_name = "gym_app/training/training_exercise_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.training = get_object_or_404(
            Training,
            pk=self.kwargs["training_pk"]
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.training = self.training

        last_order = self.training.training_exercises.aggregate(
            max_order=Max("order")
        )["max_order"]

        form.instance.order = (last_order or 0) + 1

        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["training"] = self.training
        return context

    def get_success_url(self):
        return reverse(
            "gym-app:training-detail",
            kwargs={"pk": self.training.pk}
        )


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


class TrainingSessionCreateView(LoginRequiredMixin, generic.CreateView):
    model = TrainingSession
    form_class = TrainingSessionForm
    template_name = "gym_app/training/training_session_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.schedule = get_object_or_404(
            TrainingSchedule,
            pk=kwargs["schedule_pk"],
            user=request.user
        )

        if hasattr(self.schedule, "training_sessions"):
            return redirect(
                "gym-app:training-session-detail",
                pk=self.schedule.training_sessions.pk
            )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.training = self.schedule.training
        form.instance.schedule = self.schedule
        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            "gym-app:training-session-detail",
            kwargs={"pk": self.training_session.pk}
        )


class TrainingSessionDetailView(LoginRequiredMixin, generic.DetailView):
    model = TrainingSession
    template_name = "gym_app/training/training_session_detail.html"