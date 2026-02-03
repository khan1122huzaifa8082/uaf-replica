from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.contact_page, name='page'),
    path('send/', views.send_message, name='send'),
    path('departments/', views.departments_list, name='departments'),
    path('faq/', views.faq_list, name='faq'),
]
