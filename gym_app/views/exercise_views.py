from django.db import transaction
from django.db.models import Max
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy, reverse
from django.utils import timezone
from django.views import generic, View
from django.contrib.auth.mixins import LoginRequiredMixin

from gym_app.models import Exercise, ExerciseCategory, ExerciseLog, TrainingSession, TrainingExercise, ExerciseSet, \
    TrainingSchedule
from gym_app.forms import ExerciseForm, ExerciseLogForm, ExerciseSetForm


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

    def get_queryset(self):
        return ExerciseLog.objects.filter(
            training_session__user=self.request.user
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        training_exercise = get_object_or_404(
            TrainingExercise,
            training=self.object.training_session.training,
            exercise=self.object.exercise
        )

        completed_sets = self.object.exercise_sets.filter(
            completed=True
        ).count()

        context["set_form"] = ExerciseSetForm()
        context["completed_sets"] = completed_sets
        context["target_sets"] = training_exercise.target_sets
        context["can_add_set"] = completed_sets < training_exercise.target_sets
        context["rest_seconds"] = training_exercise.rest_seconds

        return context


class ExerciseSetCreateView(LoginRequiredMixin, generic.CreateView):
    model = ExerciseSet
    form_class = ExerciseSetForm
    template_name = "gym_app/exercises/exercise_set_form.html"

    def get_training_exercise(self):
        return get_object_or_404(
            TrainingExercise,
            training=self.exercise_log.training_session.training,
            exercise=self.exercise_log.exercise
        )

    def dispatch(self, request, *args, **kwargs):
        self.exercise_log = get_object_or_404(
            ExerciseLog,
            pk=kwargs["exercise_log_pk"],
            training_session__user=request.user
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        training_exercise = self.get_training_exercise()

        completed_sets = self.exercise_log.exercise_sets.filter(
            completed=True
        ).count()

        if completed_sets >= training_exercise.target_sets:
            return redirect(
                "gym-app:training-session-exercise-log-detail",
                pk=self.exercise_log.pk
            )


        form.instance.exercise_log = self.exercise_log
        form.instance.completed = True

        last_set_number = self.exercise_log.exercise_sets.aggregate(
            Max("set_number")
        )["set_number__max"]

        form.instance.set_number = (last_set_number or 0) + 1
        return super().form_valid(form)

    def form_invalid(self, form):
        return render(
            self.request,
            "gym_app/exercises/exercise_log_detail.html",
            {
                "exerciselog": self.exercise_log,
                "set_form": form,
            }
        )

    def get_success_url(self):
        return reverse(
            "gym-app:training-session-exercise-log-detail",
            kwargs={"pk": self.exercise_log.pk}
        )


class ExerciseLogCompletedView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        with transaction.atomic():
            exercise_log = get_object_or_404(
                ExerciseLog.objects.select_for_update(),
                pk=kwargs["pk"],
                training_session__user=request.user
            )

            training_session = exercise_log.training_session

            training_exercise = get_object_or_404(
                TrainingExercise,
                training=training_session.training,
                exercise=exercise_log.exercise
            )

            completed_sets = exercise_log.exercise_sets.filter(
                completed=True
            ).count()

            if completed_sets < training_exercise.target_sets:
                return redirect(
                    "gym-app:training-session-exercise-log-detail",
                    pk=exercise_log.pk
                )

            exercise_log.status = ExerciseLog.Status.COMPLETED
            exercise_log.save(update_fields=["status"])

            all_training_exercise = training_session.training.training_exercises.all()

            for item in all_training_exercise:
                matching_log = training_session.exercise_logs.filter(
                    exercise=item.exercise,
                    status=ExerciseLog.Status.COMPLETED
                ).exists()

                if not matching_log:
                    return redirect(
                        "gym-app:training-session-detail",
                        pk=training_session.pk
                    )

            training_session.status = TrainingSession.Status.COMPLETED
            training_session.finished_at = timezone.now()
            training_session.save(
                update_fields=["status", "finished_at"]
            )

            if training_session.schedule:
                training_session.schedule.status = TrainingSchedule.Status.COMPLETED
                training_session.schedule.save(update_fields=["status"])

        return redirect(
            "gym-app:training-calendar",
        )
