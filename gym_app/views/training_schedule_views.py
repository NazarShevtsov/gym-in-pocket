from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views import generic

from gym_app.forms import TrainingScheduleForm
from gym_app.models import TrainingSchedule


class TrainingScheduleCreateView(LoginRequiredMixin, generic.CreateView):
    model = TrainingSchedule
    form_class = TrainingScheduleForm
    success_url = reverse_lazy("gym-app:training-schedule")
    template_name = "gym_app/training/training_schedule_form.html"

    def form_valid(self, form):
        form.instance.user =self.request.user
        return super().form_valid(form)


class TrainingScheduleListView(LoginRequiredMixin, generic.ListView):
    model = TrainingSchedule
    template_name = "gym_app/training/training_schedule.html"


class TrainingScheduleUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = TrainingSchedule
    form_class = TrainingScheduleForm
    success_url = reverse_lazy("gym-app:training-schedule")
    template_name = "gym_app/training/training_schedule_form.html"


class TrainingScheduleDetailView(LoginRequiredMixin, generic.DetailView):
    model = TrainingSchedule
    template_name = "gym_app/training/training_schedule_detail.html"


class TrainingScheduleDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = TrainingSchedule
    success_url = reverse_lazy("gym-app:training-schedule")
    template_name = "gym_app/training/training_schedule_delete.html"


class TrainingCalendarView(LoginRequiredMixin, generic.TemplateView):
    template_name = "gym_app/training/training_calendar.html"