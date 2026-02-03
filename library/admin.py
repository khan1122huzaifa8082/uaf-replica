from django.contrib import admin
from .models import Book, BookIssue, LibraryResource

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'isbn', 'author', 'total_copies', 'available_copies']
    list_filter = ['category', 'publication_year']
    search_fields = ['title', 'isbn', 'author']
    fieldsets = (
        ('Book Information', {
            'fields': ('title', 'isbn', 'author', 'publisher', 'publication_year')
        }),
        ('Details', {
            'fields': ('pages', 'category', 'description')
        }),
        ('Inventory', {
            'fields': ('total_copies', 'available_copies')
        }),
        ('Media', {
            'fields': ('cover_image',)
        }),
    )

@admin.register(BookIssue)
class BookIssueAdmin(admin.ModelAdmin):
    list_display = ['student', 'book', 'issue_date', 'due_date', 'is_returned']
    list_filter = ['is_returned', 'issue_date', 'due_date']
    search_fields = ['student__username', 'book__title']
    date_hierarchy = 'issue_date'

@admin.register(LibraryResource)
class LibraryResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'author', 'is_available']
    list_filter = ['resource_type', 'is_available']
    search_fields = ['title', 'author']
