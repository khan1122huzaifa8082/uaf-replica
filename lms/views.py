from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course, CourseModule, Lesson, Assignment

@login_required
def lms_dashboard(request):
    """LMS dashboard"""
    courses = Course.objects.filter(is_active=True)
    context = {'courses': courses}
    return render(request, 'lms/dashboard.html', context)

@login_required
def courses_list(request):
    """List all courses"""
    courses = Course.objects.filter(is_active=True)
    context = {'courses': courses}
    return render(request, 'lms/courses_list.html', context)

@login_required
def course_detail(request, course_id):
    """Course detail view"""
    course = get_object_or_404(Course, id=course_id, is_active=True)
    modules = course.modules.all()
    announcements = course.announcements.all()[:5]
    
    context = {
        'course': course,
        'modules': modules,
        'announcements': announcements,
    }
    return render(request, 'lms/course_detail.html', context)

@login_required
def module_detail(request, course_id, module_id):
    """Module detail view"""
    course = get_object_or_404(Course, id=course_id, is_active=True)
    module = get_object_or_404(CourseModule, id=module_id, course=course)
    lessons = module.lessons.all()
    
    context = {
        'course': course,
        'module': module,
        'lessons': lessons,
    }
    return render(request, 'lms/module_detail.html', context)

@login_required
def lesson_detail(request, course_id, lesson_id):
    """Lesson detail view"""
    course = get_object_or_404(Course, id=course_id, is_active=True)
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    context = {
        'course': course,
        'lesson': lesson,
        'module': lesson.module,
    }
    return render(request, 'lms/lesson_detail.html', context)

@login_required
def assignments_list(request, course_id):
    """List course assignments"""
    course = get_object_or_404(Course, id=course_id, is_active=True)
    assignments = course.assignments.all()
    
    context = {
        'course': course,
        'assignments': assignments,
    }
    return render(request, 'lms/assignments_list.html', context)
