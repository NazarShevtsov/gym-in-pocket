from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count, F
from django.db.models.functions import TruncMonth, TruncWeek
from django.views import generic

from gym_app.models import ExerciseLog, TrainingSession, ExerciseSet


class ProgressDashboardView(LoginRequiredMixin, generic.TemplateView):
    template_name = "gym_app/progress/progress_dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        completed_sessions = TrainingSession.objects.filter(
            user=self.request.user,
            status=TrainingSession.Status.COMPLETED
        )

        completed_exercises = ExerciseLog.objects.filter(
            training_session__user=self.request.user,
            status=ExerciseLog.Status.COMPLETED
        )

        completed_sets = ExerciseSet.objects.filter(
            exercise_log__training_session__user=self.request.user,
            completed=True
        )

        context["completed_sessions"] = completed_sessions
        context["total_workouts"] = completed_sessions.count()

        context["completed_exercises"] = completed_exercises
        context["total_exercises"] = completed_exercises.count()
        context["total_volume"] = completed_sets.aggregate(
            total_volume=Sum(
                F("weight") * F("rep")
            )
        )["total_volume"]
        context["total_volume_per_set"] = completed_sets.annotate(
            volume_per_set=F("weight") + F("rep")
        )

        context["completed_sets"] = completed_sets
        context["total_sets"] = completed_sets.count()

        context["avg_month_training"] = list(completed_sessions
            .annotate(
                month=TruncMonth("started_at"))
            .values("month")
            .annotate(
                total=Count("id")
            )
            .order_by("month")
        )

        volume_per_week = (
            completed_sets
            .annotate(week=TruncWeek("exercise_log__training_session__started_at"))
            .values("week")
            .annotate(total_volume=Sum(F("weight") * F("rep")))
            .order_by("week")
        )

        context["volume_per_week"] = [
            {
                "week": f"Tydzień {index}",
                "total_volume": item["total_volume"]
            }
            for index, item in enumerate(volume_per_week, start=1)
        ]

        return context