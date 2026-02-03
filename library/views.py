from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book, LibraryResource, BookIssue

def library_home(request):
    """Library home page"""
    total_books = Book.objects.count()
    available_books = Book.objects.filter(available_copies__gt=0).count()
    resources = LibraryResource.objects.filter(is_available=True)[:6]
    
    context = {
        'total_books': total_books,
        'available_books': available_books,
        'resources': resources,
    }
    return render(request, 'library/home.html', context)

def books_list(request):
    """List all books"""
    books = Book.objects.all()
    
    # Filter by category
    category = request.GET.get('category')
    if category:
        books = books.filter(category=category)
    
    # Search
    search = request.GET.get('search')
    if search:
        books = books.filter(
            title__icontains=search
        ) | books.filter(
            author__icontains=search
        ) | books.filter(
            isbn__icontains=search
        )
    
    # Get categories
    categories = Book.objects.values_list('category', flat=True).distinct()
    
    context = {
        'books': books,
        'categories': categories,
    }
    return render(request, 'library/books_list.html', context)

def book_detail(request, book_id):
    """Book detail view"""
    book = get_object_or_404(Book, id=book_id)
    context = {'book': book}
    return render(request, 'library/book_detail.html', context)

def resources_list(request):
    """List library resources"""
    resources = LibraryResource.objects.filter(is_available=True)
    
    # Filter by resource type
    resource_type = request.GET.get('type')
    if resource_type:
        resources = resources.filter(resource_type=resource_type)
    
    context = {
        'resources': resources,
        'resource_types': LibraryResource.RESOURCE_TYPE_CHOICES,
    }
    return render(request, 'library/resources_list.html', context)

@login_required
def my_book_issues(request):
    """View user's book issues"""
    issues = BookIssue.objects.filter(student=request.user)
    
    context = {'issues': issues}
    return render(request, 'library/my_issues.html', context)
