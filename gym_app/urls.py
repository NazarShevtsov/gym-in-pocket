from django.urls import path

from gym_app.views import (
    index,
    ExerciseListView,
    ExerciseCreateView,
    ExerciseCategoryListView,
    ExerciseCategoryCreateView, ExerciseUpdateView, ExerciseDetailView
)

urlpatterns = [
    path("", index, name="index"),
    path("exercise-category/create/", ExerciseCategoryCreateView.as_view(), name="exercise-category-create"),
    path("exercise-category/", ExerciseCategoryListView.as_view(), name="exercise-category-list"),
    path("exercise-list/", ExerciseListView.as_view(), name="exercise-list"),
    path("exercise-list/create/", ExerciseCreateView.as_view(), name="exercise-create"),
    path("exercise-list/<int:pk>/update/", ExerciseUpdateView.as_view(), name="exercise-update"),
    path("exercise-list/<int:pk>/detail/", ExerciseDetailView.as_view(), name="exercise-detail")
]

app_name = "gym_app"