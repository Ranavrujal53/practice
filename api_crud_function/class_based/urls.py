from django.urls import path
from class_based.views import *
urlpatterns = [
    path("emp_add/<id>",empview.as_view()),
    path("emp_update/<id>",empupdate.as_view()),
]
