from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import generic

from gym_app.models import TrainingSchedule


class TrainingScheduleListView(LoginRequiredMixin, generic.ListView):
    model = TrainingSchedule
    template_name = "gym_app/training/training_schedule.html"