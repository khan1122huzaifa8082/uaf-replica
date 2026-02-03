from django.contrib import admin
from .models import Course, CourseModule, Lesson, Assignment, Submission, Announcement

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'title', 'instructor', 'semester', 'is_active']
    list_filter = ['semester', 'is_active']
    search_fields = ['code', 'title']

@admin.register(CourseModule)
class CourseModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order']
    list_filter = ['course']
    ordering = ['course', 'order']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'order']
    list_filter = ['module__course']
    ordering = ['module', 'order']

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'due_date', 'total_points']
    list_filter = ['course', 'due_date']
    date_hierarchy = 'due_date'

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['assignment', 'student', 'submitted_at', 'points_earned']
    list_filter = ['assignment__course', 'submitted_at']
    search_fields = ['student__username', 'assignment__title']

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'created_by', 'created_at']
    list_filter = ['course', 'created_at']
    date_hierarchy = 'created_at'
