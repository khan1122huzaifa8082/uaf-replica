from django.contrib import admin
from .models import StudentRegistration, EnrolledCourse, Transcript, StudentPayment

@admin.register(StudentRegistration)
class StudentRegistrationAdmin(admin.ModelAdmin):
    list_display = ['registration_number', 'get_name', 'program', 'semester', 'gpa', 'is_active']
    list_filter = ['program', 'semester', 'is_active']
    search_fields = ['registration_number', 'user__first_name', 'user__last_name']
    
    def get_name(self, obj):
        return obj.user.get_full_name()
    get_name.short_description = 'Student Name'

@admin.register(EnrolledCourse)
class EnrolledCourseAdmin(admin.ModelAdmin):
    list_display = ['student', 'course_code', 'course_name', 'semester', 'grade']
    list_filter = ['semester', 'grade']
    search_fields = ['student__registration_number', 'course_code', 'course_name']

@admin.register(Transcript)
class TranscriptAdmin(admin.ModelAdmin):
    list_display = ['student', 'cumulative_gpa', 'total_credits', 'generated_date']
    list_filter = ['generated_date']
    search_fields = ['student__registration_number']

@admin.register(StudentPayment)
class StudentPaymentAdmin(admin.ModelAdmin):
    list_display = ['student', 'description', 'amount', 'due_date', 'status']
    list_filter = ['status', 'due_date']
    search_fields = ['student__registration_number', 'description']
    date_hierarchy = 'due_date'
