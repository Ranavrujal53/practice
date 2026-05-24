from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('contact/', views.contact, name='contact'),

    path('register/', views.register, name='register'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('students/', views.student_list, name='student_list'),

    path('add-student/', views.add_student, name='add_student'),

    path('update-student/<int:id>/', views.update_student, name='update_student'),

    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),
]
