from django.views import generic

from gym_app.models import TrainingExercise


class TrainingExerciseListView(generic.ListView):
    model = TrainingExercise