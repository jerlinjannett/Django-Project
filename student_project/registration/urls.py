from django.urls import path
from .views import register, edit_student, delete_student

urlpatterns = [
    path("", register, name="register"),
    path("edit/<str:id>/", edit_student, name="edit"),
    path("delete/<str:id>/", delete_student, name="delete"),
]
