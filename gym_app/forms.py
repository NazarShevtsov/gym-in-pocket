from django import forms

from gym_app.models import Exercise, ExerciseCategory


class ExerciseForm(forms.ModelForm):
    exercise_categories = forms.ModelMultipleChoiceField(
        queryset=ExerciseCategory.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True
    )

    class Meta:
        model = Exercise
        fields = "__all__"