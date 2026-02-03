from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    path('', views.library_home, name='home'),
    path('books/', views.books_list, name='books'),
    path('book/<int:book_id>/', views.book_detail, name='book-detail'),
    path('resources/', views.resources_list, name='resources'),
    path('my-issues/', views.my_book_issues, name='my-issues'),
]
