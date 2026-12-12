from django import forms
from django.forms.fields import MultipleChoiceField
from django.forms.widgets import CheckboxSelectMultiple

from gym_app.models import Exercise, ExerciseCategory, TrainingPlan, Training, TrainingExercise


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


class TrainingForm(forms.ModelForm):
    training_exercise = forms.ModelMultipleChoiceField(
        queryset=TrainingExercise.objects.all(),
        widget=CheckboxSelectMultiple()
    )

    class Meta:
        model = Training
        fields = ("name", "training_exercise")