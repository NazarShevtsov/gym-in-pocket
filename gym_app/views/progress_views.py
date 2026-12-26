from decimal import Decimal

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count, F, Q
from django.db.models.functions import TruncMonth, TruncWeek, Coalesce
from django.views import generic

from gym_app.forms import ExerciseNameSearchForm
from gym_app.models import ExerciseLog, TrainingSession, ExerciseSet, Exercise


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
            volume_per_set=F("weight") * F("rep")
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

        last_trainings = (
            completed_sessions
            .annotate(
                training_name=F("training__name"),
                date=F("finished_at"),
                total_volume=Coalesce(
                    Sum(
                        F("exercise_logs__exercise_sets__weight")
                        * F("exercise_logs__exercise_sets__rep"),
                        filter=Q(exercise_logs__exercise_sets__completed=True)
                    ),
                    Decimal("0.00")
                )
            )
            .select_related("training")
            .order_by("-finished_at")[:5]
        )

        context["last_trainings"] = last_trainings

        form = ExerciseNameSearchForm(self.request.GET or None)

        exercises = ExerciseLog.objects.none()
        search_performed = False

        if form.is_valid() and form.cleaned_data["name"]:
            search_performed = True
            exercises = Exercise.objects.filter(
                exercise_logs__training_session__user=self.request.user,
                exercise_logs__training_session__status=TrainingSession.Status.COMPLETED,
                exercise_logs__status=ExerciseLog.Status.COMPLETED,
                name__icontains=form.cleaned_data["name"]
            ).distinct()

        context["search_form"] = form
        context["exercises"] = exercises
        context["search_performed"] = search_performed

        return context


class ExerciseProgressView(LoginRequiredMixin, generic.DetailView):
    model = Exercise