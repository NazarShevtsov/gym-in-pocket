from http.client import HTTPResponse

from django.shortcuts import render


def index(request) -> HTTPResponse:
    context = {}
    return render(request, "gym_app/index.html", context=context)