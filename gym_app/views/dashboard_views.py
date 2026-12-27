from django.db.models import F
from django.utils import timezone

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import generic

from gym_app.models import TrainingSession, TrainingSchedule, TrainingExercise
from user.models import User


class UserDashboardView(LoginRequiredMixin, generic.TemplateView):
    template_name = "gym_app/dashboard/user_dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user

        completed_sessions = TrainingSession.objects.filter(
            user=user,
            status=TrainingSession.Status.COMPLETED
        )

        current_date = timezone.localdate()

        completed_sessions_this_month = TrainingSession.objects.filter(
            user=user,
            status=TrainingSession.Status.COMPLETED,
            finished_at__year=current_date.year,
            finished_at__month=current_date.month
        ).count()

        training_soon = TrainingSchedule.objects.filter(
            user=user,
            schedule_date__gte=current_date
        )

        last_training = completed_sessions.annotate(
            training_name=F("training__name"),
            date=F("finished_at")
        ).select_related("training").order_by("-finished_at").first()

        number_of_exercises = TrainingExercise.objects.filter(
            training__in=training_soon.values_list("training", flat=True)
        ).count()

        context["user"] = user
        context["current_date"] = current_date
        context["total_workouts"] = completed_sessions.count()
        context["completed_trainings"] = completed_sessions_this_month
        context["training_soon"] = training_soon
        context["number_of_exercises"] = number_of_exercises
        context["last_training"] = last_training

        return context


class AdminDashboardView(LoginRequiredMixin, generic.TemplateView):
    template_name = "gym_app/dashboard/admin_dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user

        number_of_users = User.objects.count()

        context["user"] = user
        context["number_of_users"] = number_of_users
        return context