from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True)
    author = models.CharField(max_length=200)
    publisher = models.CharField(max_length=200)
    publication_year = models.IntegerField()
    pages = models.IntegerField()
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    total_copies = models.IntegerField(default=1)
    available_copies = models.IntegerField(default=1)
    cover_image = models.FileField(upload_to='library/covers/', null=True, blank=True)
    added_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['title']
        indexes = [
            models.Index(fields=['isbn']),
            models.Index(fields=['title']),
        ]
    
    def __str__(self):
        return self.title


class BookIssue(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    is_returned = models.BooleanField(default=False)
    fine_paid = models.BooleanField(default=False)
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    class Meta:
        ordering = ['-issue_date']
    
    def __str__(self):
        return f"{self.student.username} - {self.book.title}"


class LibraryResource(models.Model):
    RESOURCE_TYPE_CHOICES = [
        ('journal', 'Journal/Magazine'),
        ('research_paper', 'Research Paper'),
        ('thesis', 'Thesis'),
        ('ebook', 'E-Book'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPE_CHOICES)
    description = models.TextField()
    url = models.URLField(blank=True)
    file = models.FileField(upload_to='library/resources/', blank=True)
    author = models.CharField(max_length=200, blank=True)
    published_date = models.DateField(null=True, blank=True)
    is_available = models.BooleanField(default=True)
    added_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'Library Resources'
    
    def __str__(self):
        return self.title
