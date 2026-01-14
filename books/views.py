from django.shortcuts import render
from .models import Book

def books_list(request):
    books = Book.objects.filter(is_published=True)
    years = Book.objects.filter(is_published=True).values_list('year', flat=True).distinct().order_by('-year')
    return render(request, 'books/books_list.html', {'books': books, 'years': years})

def book_detail(request, book_id):
    book = Book.objects.get(id = book_id)
    return render(request, 'books/book_detail.html', {'book': book})

def books_by_year(request, year):
    books = Book.objects.filter(year=year, is_published=True)
    return render(request, 'books/books_by_year.html', {'books': books, 'year': year})

def about(request):
    return render(request, 'books/about.html')