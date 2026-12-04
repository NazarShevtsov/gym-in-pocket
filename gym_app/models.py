from django.db import models
from django.utils import timezone

from user.models import User


class ExerciseCategory(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "exercise category"
        verbose_name_plural = "exercise categories"


    def __str__(self) -> str:
        return self.name


class Exercise(models.Model):
    name = models.CharField(max_length=255, null=False, blank=False, unique=True)
    image = models.ImageField(null=True, blank=True)
    description = models.CharField()
    exercise_category = models.ForeignKey(
        ExerciseCategory,
        on_delete=models.CASCADE,
        related_name="exercises"
    )

    def __str__(self) -> str:
        return f"{self.name} {self.exercise_category.name}"


class TrainingPlan(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="training_plans"
    )

    def __str__(self) -> str:
        return self.name


class Training(models.Model):
    name = models.CharField(max_length=200, unique=True)
    training_plan = models.ForeignKey(
        TrainingPlan,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="trainings"
    )


class TrainingExercise(models.Model):
    order = models.IntegerField()
    target_sets = models.IntegerField()
    target_reps = models.IntegerField()
    rest_time = models.IntegerField()
    training = models.ForeignKey(
        Training,
        on_delete=models.CASCADE,
        related_name="training_exercises"
    )
    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.CASCADE,
        related_name="training_exercises"
    )


class TrainingSession(models.Model):
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="training_sessions")
    training = models.ForeignKey(Training, on_delete=models.CASCADE, related_name="training_sessions")