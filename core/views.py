from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import (
    Page, Program, Faculty, Announcement, Event, 
    AdmissionRequirement, ContactSubmission
)


def index(request):
    """Home page view"""
    announcements = Announcement.objects.filter(is_published=True)[:5]
    events = Event.objects.filter(is_published=True)[:4]
    programs = Program.objects.filter(is_active=True)[:6]
    
    context = {
        'announcements': announcements,
        'events': events,
        'programs': programs,
    }
    return render(request, 'core/index.html', context)


def about(request):
    """About UAF page"""
    page = get_object_or_404(Page, slug='about', is_published=True)
    context = {'page': page}
    return render(request, 'core/about.html', context)


def programs_list(request):
    """List all programs"""
    programs = Program.objects.filter(is_active=True)
    
    # Filter by degree level
    degree_level = request.GET.get('level')
    if degree_level:
        programs = programs.filter(degree_level=degree_level)
    
    # Search
    search = request.GET.get('search')
    if search:
        programs = programs.filter(
            Q(name__icontains=search) | Q(description__icontains=search)
        )
    
    context = {
        'programs': programs,
        'degree_levels': Program.DEGREE_LEVEL_CHOICES,
    }
    return render(request, 'core/programs_list.html', context)


def program_detail(request, slug):
    """Program detail page"""
    program = get_object_or_404(Program, slug=slug, is_active=True)
    admission_requirements = program.admission_requirements.all()
    
    context = {
        'program': program,
        'admission_requirements': admission_requirements,
    }
    return render(request, 'core/program_detail.html', context)


def faculty_list(request):
    """List all faculty members"""
    faculty_members = Faculty.objects.all().select_related('user')
    
    # Filter by department
    department = request.GET.get('department')
    if department:
        faculty_members = faculty_members.filter(department=department)
    
    # Get unique departments
    departments = Faculty.objects.values_list('department', flat=True).distinct()
    
    context = {
        'faculty_members': faculty_members,
        'departments': departments,
    }
    return render(request, 'core/faculty_list.html', context)


def faculty_detail(request, faculty_id):
    """Faculty member detail page"""
    faculty = get_object_or_404(Faculty, id=faculty_id)
    
    context = {'faculty': faculty}
    return render(request, 'core/faculty_detail.html', context)


def announcements(request):
    """Announcements page"""
    announcements = Announcement.objects.filter(is_published=True)
    
    # Filter by category
    category = request.GET.get('category')
    if category:
        announcements = announcements.filter(category=category)
    
    context = {
        'announcements': announcements,
        'categories': Announcement._meta.get_field('category').choices,
    }
    return render(request, 'core/announcements.html', context)


def events_list(request):
    """List all events"""
    from django.utils import timezone
    
    # Get upcoming events
    events = Event.objects.filter(
        is_published=True,
        start_date__gte=timezone.now()
    ).order_by('start_date')
    
    # Filter by category
    category = request.GET.get('category')
    if category:
        events = events.filter(category=category)
    
    context = {
        'events': events,
        'categories': Event._meta.get_field('category').choices,
    }
    return render(request, 'core/events_list.html', context)


def event_detail(request, event_id):
    """Event detail page"""
    event = get_object_or_404(Event, id=event_id, is_published=True)
    
    context = {'event': event}
    return render(request, 'core/event_detail.html', context)


def admissions(request):
    """Admissions page"""
    programs = Program.objects.filter(is_active=True)
    page = get_object_or_404(Page, slug='admissions', is_published=True)
    
    context = {
        'page': page,
        'programs': programs,
    }
    return render(request, 'core/admissions.html', context)


def page_detail(request, slug):
    """Generic page detail view"""
    page = get_object_or_404(Page, slug=slug, is_published=True)
    
    context = {'page': page}
    return render(request, 'core/page_detail.html', context)
