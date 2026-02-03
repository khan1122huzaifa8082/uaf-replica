from django.urls import path
from . import views

app_name = 'lms'

urlpatterns = [
    path('', views.lms_dashboard, name='dashboard'),
    path('courses/', views.courses_list, name='courses'),
    path('course/<int:course_id>/', views.course_detail, name='course-detail'),
    path('course/<int:course_id>/module/<int:module_id>/', views.module_detail, name='module-detail'),
    path('course/<int:course_id>/lesson/<int:lesson_id>/', views.lesson_detail, name='lesson-detail'),
    path('course/<int:course_id>/assignments/', views.assignments_list, name='assignments'),
]
