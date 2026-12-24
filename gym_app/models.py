import os.path
import uuid

from django.db import models
from django.utils import timezone
from django.utils.text import slugify

from user.models import User


class ExerciseCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = "exercise category"
        verbose_name_plural = "exercise categories"


    def __str__(self) -> str:
        return self.name


def exercise_image_path(instance, filename):
    _, extension = os.path.splitext(filename)
    return os.path.join(
        "uploads/images/",
        f"{slugify(instance.name)}-{uuid.uuid4()}{extension}"
    )


class Exercise(models.Model):
    name = models.CharField(max_length=255, unique=True)
    image = models.ImageField(null=True, blank=True, upload_to=exercise_image_path)
    description = models.TextField(blank=True)
    exercise_category = models.ManyToManyField(
        ExerciseCategory,
        related_name="exercises"
    )

    def __str__(self) -> str:
        return f"{self.name}"


class Training(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self) -> str:
        return self.name


class TrainingPlan(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="training_plans"
    )
    training = models.ManyToManyField(
        Training,
        related_name="training_plans",
        blank=True
    )

    def __str__(self) -> str:
        return self.name


class TrainingExercise(models.Model):
    order = models.PositiveSmallIntegerField()
    target_weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )
    target_sets = models.PositiveSmallIntegerField()
    target_reps = models.PositiveSmallIntegerField()
    rest_seconds = models.PositiveIntegerField(default=90)
    training = models.ForeignKey(
        Training,
        on_delete=models.CASCADE,
        related_name="training_exercises"
    )
    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.PROTECT,
        related_name="training_exercises"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["training", "order"],
                name="unique_exercise_order_per_training"
            )
        ]

    def __str__(self) -> str:
        return self.exercise.name


class TrainingSchedule(models.Model):

    class Status(models.TextChoices):
        COMPLETED = "completed", "Completed"
        SKIPPED = "skipped", "Skipped"
        IN_PROGRESS = "in_progress", "In progress"
        PLANNED = "planned", "Planned"

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="training_schedule"
    )

    training = models.ForeignKey(
        Training,
        on_delete=models.CASCADE,
        related_name="training_schedule"
    )

    schedule_date = models.DateField()
    status = models.CharField(
        max_length=50,
        choices=Status.choices,
        default=Status.PLANNED
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "training", "schedule_date"],
                name="unique_training_schedule_per_day"
            )
        ]

    def __str__(self) -> str:
        return f"{self.training.name} - {self.schedule_date}"


class TrainingSession(models.Model):

    class Status(models.TextChoices):
        COMPLETED = "completed", "Completed"
        IN_PROGRESS = "in_progress", "In progress"
        CANCELLED = "cancelled", "Cancelled"

    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=50,
        choices=Status.choices,
        default=Status.IN_PROGRESS
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="training_session")
    training = models.ForeignKey(
        Training,
        on_delete=models.SET_NULL,
        related_name="training_sessions",
        null=True
    )
    schedule = models.OneToOneField(
        TrainingSchedule,
        on_delete=models.SET_NULL,
        related_name="training_sessions",
        null=True,
        blank=True
    )

    def __str__(self) -> str:
        return f"{self.schedule}"


class ExerciseLog(models.Model):
    class Status(models.TextChoices):
        IN_PROGRESS = "in_progress", "In progress"
        COMPLETED = "completed", "Completed"
        SKIPPED = "skipped", "Skipped"

    status = models.CharField(
        max_length=50,
        choices=Status.choices,
        default=Status.IN_PROGRESS
    )

    order = models.PositiveSmallIntegerField()
    training_session = models.ForeignKey(
        TrainingSession,
        on_delete=models.CASCADE,
        related_name="exercise_logs"
    )
    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.PROTECT,
        related_name="exercise_logs"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["training_session", "order"],
                name="unique_exercise_order_per_session"
            )
        ]

    def __str__(self) -> str:
        return self.exercise.name


class ExerciseSet(models.Model):
    set_number = models.PositiveSmallIntegerField()
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    rep = models.PositiveSmallIntegerField()
    completed = models.BooleanField(default=False)
    exercise_log = models.ForeignKey(
        ExerciseLog,
        on_delete=models.CASCADE,
        related_name="exercise_sets"
    )

    class Meta:
        ordering = ["set_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["exercise_log", "set_number"],
                name="unique_set_number_per_exercise_log"
            )
        ]