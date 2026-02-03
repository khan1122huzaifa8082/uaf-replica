from django.contrib import admin
from .models import ContactMessage, Department, FAQ

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'category', 'is_read', 'replied', 'created_at']
    list_filter = ['category', 'is_read', 'replied', 'created_at']
    search_fields = ['name', 'email', 'subject']
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Message Details', {
            'fields': ('name', 'email', 'phone', 'subject', 'category', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'replied', 'reply_message')
        }),
    )

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'head_name']
    search_fields = ['name', 'email']

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'is_active', 'order']
    list_filter = ['category', 'is_active']
    search_fields = ['question', 'answer']
    ordering = ['order']
