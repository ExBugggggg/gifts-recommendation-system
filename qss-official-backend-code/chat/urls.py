from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("start_conversation", views.start_conversation, name="start_conversation"),
    path("end_conversation", views.end_conversation, name="end_conversation"),
    path("select_recommended_items", views.select_recommended_items, name="select_recommended_items"),
    path("process_conversation", views.process_conversation, name="process_conversation"),
    path("health_check", views.health_check, name="health_check"),
    path("generate_report", views.generate_report, name="generate_report"),
]