from django import forms
from django.forms.fields import MultipleChoiceField
from django.forms.widgets import CheckboxSelectMultiple

from gym_app.models import Exercise, ExerciseCategory, TrainingPlan, Training, TrainingExercise, TrainingSchedule, \
    TrainingSession, ExerciseLog, ExerciseSet


class ExerciseForm(forms.ModelForm):

    class Meta:
        model = Exercise
        fields = ("name", "image", "description", "exercise_category")

        widgets = {
            "image": forms.FileInput(),
            "exercise_category": forms.CheckboxSelectMultiple(),
        }


class TrainingPlanForm(forms.ModelForm):
    training = forms.ModelMultipleChoiceField(
        queryset=Training.objects.all(),
        widget=CheckboxSelectMultiple()
    )
    class Meta:
        model = TrainingPlan
        fields = ("name", "description", "training")


class TrainingExerciseForm(forms.ModelForm):
    class Meta:
        model = TrainingExercise
        fields = (
            "exercise",
            "target_weight",
            "target_sets",
            "target_reps",
            "rest_seconds",
        )


class TrainingScheduleForm(forms.ModelForm):
    class Meta:
        model = TrainingSchedule
        fields = ("training", "schedule_date",)


class TrainingSessionForm(forms.ModelForm):
    class Meta:
        model = TrainingSession
        fields = ()


class ExerciseLogForm(forms.ModelForm):
    class Meta:
        model = ExerciseLog
        fields = ()


class ExerciseSetForm(forms.ModelForm):
    class Meta:
        model = ExerciseSet
        fields = ("weight", "rep",)


class ExerciseNameSearchForm(forms.Form):
    name = forms.CharField(max_length=255, required=False)