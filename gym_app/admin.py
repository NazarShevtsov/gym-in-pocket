from django.contrib import admin

from gym_app.models import Exercise, ExerciseCategory, TrainingPlan, Training, TrainingExercise, TrainingSession, \
    ExerciseLog, ExerciseSet, TrainingSchedule


# Register your models here.

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(ExerciseCategory)
class ExerciseCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(ExerciseLog)
class ExerciseLogAdmin(admin.ModelAdmin):
    list_display = ("exercise",)


@admin.register(ExerciseSet)
class ExerciseSetAdmin(admin.ModelAdmin):
    list_display = ("set_number", "weight", "rep",)


@admin.register(TrainingPlan)
class TrainingPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "user",)


@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    list_display = ("name", "training_plan",)
    list_filter = ("training_plan", )


@admin.register(TrainingExercise)
class TrainingExerciseAdmin(admin.ModelAdmin):
    list_display = ("exercise", "training", "target_sets", "target_reps",)


@admin.register(TrainingSession)
class TrainingSessionAdmin(admin.ModelAdmin):
    list_display = ("user", "training", "started_at", "finished_at",)
    list_filter = ("user", "started_at",)


@admin.register(TrainingSchedule)
class TrainingScheduleAdmin(admin.ModelAdmin):
    list_display = ("user", "training", "schedule_date",)
    list_filter = ("user", "schedule_date",)

