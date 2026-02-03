"""
Subdomain routing for UAF University Website
Handles routing between main site and subdomains (lms, student, library, etc.)
"""

from django.urls import path, include
from django.views.generic import TemplateView

# Main domain patterns
main_patterns = [
    path('', include('core.urls', namespace='core')),
    path('news/', include('news.urls', namespace='news')),
    path('library/', include('library.urls', namespace='library')),
    path('contact/', include('contact.urls', namespace='contact')),
    path('api/', include('rest_framework.urls')),
]

# LMS subdomain patterns
lms_patterns = [
    path('', include('lms.urls', namespace='lms')),
]

# Student Portal subdomain patterns
student_patterns = [
    path('', include('student_portal.urls', namespace='student')),
]

# API subdomain patterns (for REST API)
api_patterns = [
    path('v1/', include('rest_framework.urls')),
    path('v1/news/', include('news.urls', namespace='news_api')),
]

# Subdomain router function
def get_urlconf():
    """
    Returns appropriate URL configuration based on subdomain
    Can be used with middleware or called directly
    """
    return {
        'main': main_patterns,
        'lms': lms_patterns,
        'student': student_patterns,
        'api': api_patterns,
    }

# Main URL patterns for development/local testing
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
] + main_patterns
