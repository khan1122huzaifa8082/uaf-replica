from django.contrib import admin
from .models import (
    UserProfile, Page, Program, Faculty, Announcement, 
    Event, AdmissionRequirement, ContactSubmission
)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'role', 'department', 'created_at']
    list_filter = ['role', 'department', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'registration_number']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Name'


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_published', 'created_at', 'updated_at']
    list_filter = ['is_published', 'created_at']
    search_fields = ['title', 'slug']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'degree_level', 'department', 'is_active']
    list_filter = ['degree_level', 'department', 'is_active']
    search_fields = ['name', 'department']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'designation', 'department']
    list_filter = ['department', 'designation']
    search_fields = ['user__first_name', 'user__last_name', 'department']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Name'


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_published', 'publish_date']
    list_filter = ['category', 'is_published', 'publish_date']
    search_fields = ['title', 'content']
    date_hierarchy = 'publish_date'


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'start_date', 'location', 'is_published']
    list_filter = ['category', 'is_published', 'start_date']
    search_fields = ['title', 'description', 'location']
    date_hierarchy = 'start_date'


@admin.register(AdmissionRequirement)
class AdmissionRequirementAdmin(admin.ModelAdmin):
    list_display = ['program', 'title', 'order']
    list_filter = ['program']
    search_fields = ['title', 'program__name']


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'name', 'email', 'subject', 'message']
    
    def has_add_permission(self, request):
        return False
