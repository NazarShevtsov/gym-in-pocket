from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http.response import JsonResponse
from django.urls import reverse_lazy, reverse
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

    def get_initial(self):
        schedule_date_initial = super().get_initial()
        schedule_date = self.request.GET.get("date")

        if schedule_date:
            schedule_date_initial["schedule_date"] = schedule_date

        return schedule_date_initial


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


class TrainingScheduleEventView(LoginRequiredMixin, generic.View):
    model = TrainingSchedule

    def get(self, request, *args, **kwargs):
        queryset = TrainingSchedule.objects.filter(user=self.request.user)
        queryset = queryset.select_related("training")

        json_result = []
        for query in queryset:
            json_result.append({
                "id": query.id,
                "title": query.training.name,
                "start": query.schedule_date,
                "status": query.status,
                "detail_url": reverse("gym-app:training-schedule-detail", kwargs={"pk": query.id})
            })
        return JsonResponse(json_result, safe=False)



class TrainingCalendarView(LoginRequiredMixin, generic.TemplateView):
    template_name = "gym_app/training/training_calendar.html"