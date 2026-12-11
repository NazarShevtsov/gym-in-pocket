from django.urls import path

from gym_app.views import (
    index,
    ExerciseListView,
    ExerciseCreateView,
    ExerciseCategoryListView,
    ExerciseCategoryCreateView
)

urlpatterns = [
    path("", index, name="index"),
    path("exercise-category/create/", ExerciseCategoryCreateView.as_view(), name="exercise-category-create"),
    path("exercise-category/", ExerciseCategoryListView.as_view(), name="exercise-category-list"),
    path("exercise-list/", ExerciseListView.as_view(), name="exercise-list"),
    path("exercise-list/create/", ExerciseCreateView.as_view(), name="exercise-create")
]

app_name = "gym_app"