from django import forms

from gym_app.models import Exercise, ExerciseCategory


class ExerciseForm(forms.ModelForm):

    class Meta:
        model = Exercise
        fields = ("name", "image", "description", "exercise_category")

        widgets = {
            "image": forms.FileInput(),
            "exercise_category": forms.CheckboxSelectMultiple(),
        }