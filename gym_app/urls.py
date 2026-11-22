from django.urls import path

from gym_app.views import index, ExerciseListView, ExerciseCategoryListView

urlpatterns = [
    path("", index, name="index"),
    path("exercise-category/", ExerciseCategoryListView.as_view(), name="exercise-category-list"),
    path("exercise-list/", ExerciseListView.as_view(), name="exercise-list"),
]

app_name = "gym_app"