from django.urls import path

from gym_app import views

urlpatterns = [
    #Index endpoints
    path("", views.index, name="index"),

    #Exercise category endpoints
    path("exercise-category/create/", views.ExerciseCategoryCreateView.as_view(), name="exercise-category-create"),
    path("exercise-category/", views.ExerciseCategoryListView.as_view(), name="exercise-category-list"),

    #Exercise endpoints
    path("exercise-list/", views.ExerciseListView.as_view(), name="exercise-list"),
    path("exercise-list/create/", views.ExerciseCreateView.as_view(), name="exercise-create"),
    path("exercise-list/<int:pk>/update/", views.ExerciseUpdateView.as_view(), name="exercise-update"),
    path("exercise-list/<int:pk>/detail/", views.ExerciseDetailView.as_view(), name="exercise-detail"),

    #Exercise log endpoints
    path("exercise-log/<int:exercise_log_pk>/start-set/", views.ExerciseSetCreateView.as_view(), name="exercise-set-create"),
    path("exercise-log/<int:pk>/complete/", views.ExerciseLogCompletedView.as_view(), name="exercise-log-complete"),

    #Training plan endpoints
    path("training-plan/create/", views.TrainingPlanCreateView.as_view(), name="training-plan-create"),
    path("training-plan/<int:pk>/update/", views.TrainingPlanUpdateView.as_view(), name="training-plan-update"),
    path("training-plan/<int:pk>/detail/", views.TrainingPlanDetailView.as_view(), name="training-plan-detail"),
    path("training-plan/<int:pk>/delete/", views.TrainingPlanDeleteView.as_view(), name="training-plan-delete"),
    path("training-plan/list/", views.TrainingPlanListView.as_view(), name="training-plan-list"),

    #Training endpoints
    path("training-list/create/", views.TrainingCreateView.as_view(), name="training-create"),
    path("training-list/<int:pk>/update/", views.TrainingUpdateView.as_view(), name="training-update"),
    path("training-list/<int:pk>/detail/", views.TrainingDetailView.as_view(), name="training-detail"),
    path("training-list/", views.TrainingListView.as_view(), name="training-list"),
    path("training-list/<int:training_pk>/exercise/create/", views.TrainingExerciseCreateView.as_view(), name="training-exercise-create"),

    #Training exercise endpoints
    path("training-exercise-list/<int:pk>/detail/", views.TrainingExerciseDetailView.as_view(), name="training-exercise-detail"),
    path("training-exercise-list/<int:pk>/update/", views.TrainingExerciseUpdateView.as_view(), name="training-exercise-update"),
    path("training-exercise-list/<int:pk>/delete/", views.TrainingExerciseDeleteView.as_view(), name="training-exercise-delete"),
    path("training-exercise-list/", views.TrainingExerciseListView.as_view(), name="training-exercise-list"),

    #Training schedule endpoints
    path("training-schedule/create/", views.TrainingScheduleCreateView.as_view(), name="training-schedule-create"),
    path("training-schedule/<int:pk>/update/", views.TrainingScheduleUpdateView.as_view(), name="training-schedule-update"),
    path("training-schedule/<int:pk>/detail/", views.TrainingScheduleDetailView.as_view(), name="training-schedule-detail"),
    path("training-schedule/<int:pk>/delete/", views.TrainingScheduleDeleteView.as_view(), name="training-schedule-delete"),
    path("training-schedule/", views.TrainingScheduleListView.as_view(), name="training-schedule"),
    path("training-schedule/calendar/", views.TrainingCalendarView.as_view(), name="training-calendar"),
    path("training-schedule/calendar/events/", views.TrainingScheduleEventView.as_view(), name="training-calendar-events"),

    #Training sessions endpoints
    path("training-session/<int:schedule_pk>/create/", views.TrainingSessionCreateView.as_view(), name="training-session-create"),
    path("training-session/<int:pk>/detail/", views.TrainingSessionDetailView.as_view(), name="training-session-detail"),
    path("training-session/<int:session_pk>/exercise/<int:training_exercise_pk>/start/", views.ExerciseLogCreateView.as_view(), name="training-exercise-log-create"),
    path("training-session/exercise-log/<int:pk>/detail", views.ExerciseLogDetailView.as_view(), name="training-session-exercise-log-detail"),

    #Progress endpoints
    path("dashboard/progress", views.ProgressDashboardView.as_view(), name="dashboard-dashboard"),
    path("dashboard/exercise-progress/exercise/<int:pk>/detail/", views.ExerciseProgressView.as_view(), name="dashboard-exercise"),

    #Users dashboard endpoints
    path("dashboard/", views.UserDashboardView.as_view(), name="dashboard-user"),
    path("dashboard/admin/", views.AdminDashboardView.as_view(), name="dashboard-admin")
]

app_name = "gym_app"