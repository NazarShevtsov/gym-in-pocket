from django.urls import path

from gym_app import views

urlpatterns = [
    path("", views.index_view, name="index"),
    path("exercise-category/create/", views.ExerciseCategoryCreateView.as_view(), name="exercise-category-create"),
    path("exercise-category/", views.ExerciseCategoryListView.as_view(), name="exercise-category-list"),
    path("exercise-list/", views.ExerciseListView.as_view(), name="exercise-list"),
    path("exercise-list/create/", views.ExerciseCreateView.as_view(), name="exercise-create"),
    path("exercise-list/<int:pk>/update/", views.ExerciseUpdateView.as_view(), name="exercise-update"),
    path("exercise-list/<int:pk>/detail/", views.ExerciseDetailView.as_view(), name="exercise-detail"),
    path("training/exercises/", views.TrainingExerciseListView.as_view(), name="training-exercise")
]

app_name = "gym_app"