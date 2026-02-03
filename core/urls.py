from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('programs/', views.programs_list, name='programs'),
    path('program/<slug:slug>/', views.program_detail, name='program-detail'),
    path('faculty/', views.faculty_list, name='faculty'),
    path('faculty/<int:faculty_id>/', views.faculty_detail, name='faculty-detail'),
    path('announcements/', views.announcements, name='announcements'),
    path('events/', views.events_list, name='events'),
    path('event/<int:event_id>/', views.event_detail, name='event-detail'),
    path('admissions/', views.admissions, name='admissions'),
    path('page/<slug:slug>/', views.page_detail, name='page-detail'),
]
