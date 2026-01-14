from django.urls import path
from . import views

urlpatterns = [
    path('', views.books_list, name='books_list'),
    path('<int:book_id>/', views.book_detail, name='book_detail'),
    path('year/<int:year>/', views.books_by_year, name='books_by_year'),
    path('about/', views.about, name='about')
]