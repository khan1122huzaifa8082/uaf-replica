from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User

# User Profiles
class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('faculty', 'Faculty'),
        ('admin', 'Administrator'),
        ('staff', 'Staff'),
        ('visitor', 'Visitor'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='visitor')
    phone = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)
    profile_picture = models.FileField(upload_to='profiles/', null=True, blank=True)
    registration_number = models.CharField(max_length=50, unique=True, null=True, blank=True)
    department = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
    
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.role})"


# Page Management
class Page(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    content = models.TextField()
    meta_description = models.CharField(max_length=160, blank=True)
    meta_keywords = models.CharField(max_length=200, blank=True)
    is_published = models.BooleanField(default=True)
    featured_image = models.FileField(upload_to='pages/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Page'
        verbose_name_plural = 'Pages'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


# Programs/Degrees
class Program(models.Model):
    DEGREE_LEVEL_CHOICES = [
        ('diploma', 'Diploma'),
        ('bachelor', "Bachelor's"),
        ('master', "Master's"),
        ('phd', 'PhD'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    degree_level = models.CharField(max_length=20, choices=DEGREE_LEVEL_CHOICES)
    description = models.TextField()
    duration = models.CharField(max_length=50, help_text="e.g., 4 years")
    department = models.CharField(max_length=100)
    intake_capacity = models.IntegerField(default=50)
    featured_image = models.FileField(upload_to='programs/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Program'
        verbose_name_plural = 'Programs'
        ordering = ['degree_level', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.get_degree_level_display()})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


# Faculty/Teachers
class Faculty(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='faculty')
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    specialization = models.CharField(max_length=200)
    bio = models.TextField()
    office_location = models.CharField(max_length=100, blank=True)
    office_hours = models.TextField(blank=True, help_text="e.g., Monday-Friday, 2-5 PM")
    research_interests = models.TextField(blank=True)
    profile_picture = models.FileField(upload_to='profiles/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Faculty'
        verbose_name_plural = 'Faculty Members'
        ordering = ['department', 'user__last_name']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.designation}"


# Announcements
class Announcement(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=50, choices=[
        ('general', 'General'),
        ('academic', 'Academic'),
        ('event', 'Event'),
        ('urgent', 'Urgent'),
        ('holiday', 'Holiday'),
    ], default='general')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='core_announcements')
    is_published = models.BooleanField(default=True)
    publish_date = models.DateTimeField(auto_now_add=True)
    expiry_date = models.DateTimeField(null=True, blank=True)
    featured_image = models.FileField(upload_to='announcements/', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Announcement'
        verbose_name_plural = 'Announcements'
        ordering = ['-publish_date']
    
    def __str__(self):
        return self.title


# Events
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    location = models.CharField(max_length=200)
    organizer = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=[
        ('seminar', 'Seminar'),
        ('workshop', 'Workshop'),
        ('conference', 'Conference'),
        ('cultural', 'Cultural'),
        ('sports', 'Sports'),
        ('other', 'Other'),
    ], default='other')
    featured_image = models.FileField(upload_to='events/', null=True, blank=True)
    registration_required = models.BooleanField(default=False)
    max_attendees = models.IntegerField(null=True, blank=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ['-start_date']
    
    def __str__(self):
        return self.title


# Admission Requirements
class AdmissionRequirement(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name='admission_requirements')
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.IntegerField(default=0)
    
    class Meta:
        verbose_name = 'Admission Requirement'
        verbose_name_plural = 'Admission Requirements'
        ordering = ['order']
    
    def __str__(self):
        return f"{self.program.name} - {self.title}"


# Contact Submissions
class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Contact Submission'
        verbose_name_plural = 'Contact Submissions'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
