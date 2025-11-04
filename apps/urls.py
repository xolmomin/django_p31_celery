from django.shortcuts import render
from django.urls import path

from apps.views import manage_task_view, check_task_view

urlpatterns = [
    path('order-burger', manage_task_view),
    path('order-burger/check-status/<uuid:pk>', check_task_view),
]