from django.urls import path
from . import views

app_name = 'student'

urlpatterns = [
    path('', views.student_dashboard, name='dashboard'),
    path('profile/', views.student_profile, name='profile'),
    path('courses/', views.enrolled_courses, name='courses'),
    path('transcript/', views.transcript, name='transcript'),
    path('payments/', views.payments, name='payments'),
]
