from django.urls import path
from gym_app.views import index

urlpatterns = [
    path("", index, name="index"),
]

app_name = "gym_app"