from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import StudentRegistration, EnrolledCourse, Transcript, StudentPayment

@login_required
def student_dashboard(request):
    """Student portal dashboard"""
    try:
        student = StudentRegistration.objects.get(user=request.user)
    except StudentRegistration.DoesNotExist:
        student = None
    
    context = {'student': student}
    return render(request, 'student_portal/dashboard.html', context)

@login_required
def student_profile(request):
    """Student profile view"""
    try:
        student = StudentRegistration.objects.get(user=request.user)
    except StudentRegistration.DoesNotExist:
        student = None
    
    context = {'student': student}
    return render(request, 'student_portal/profile.html', context)

@login_required
def enrolled_courses(request):
    """View enrolled courses"""
    try:
        student = StudentRegistration.objects.get(user=request.user)
        courses = EnrolledCourse.objects.filter(student=student)
    except StudentRegistration.DoesNotExist:
        student = None
        courses = []
    
    context = {
        'student': student,
        'courses': courses,
    }
    return render(request, 'student_portal/courses.html', context)

@login_required
def transcript(request):
    """View transcript"""
    try:
        student = StudentRegistration.objects.get(user=request.user)
        transcript = Transcript.objects.get(student=student)
        courses = EnrolledCourse.objects.filter(student=student)
    except StudentRegistration.DoesNotExist:
        student = None
        transcript = None
        courses = []
    except Transcript.DoesNotExist:
        transcript = None
        courses = []
    
    context = {
        'student': student,
        'transcript': transcript,
        'courses': courses,
    }
    return render(request, 'student_portal/transcript.html', context)

@login_required
def payments(request):
    """View payment records"""
    try:
        student = StudentRegistration.objects.get(user=request.user)
        payments = StudentPayment.objects.filter(student=student)
    except StudentRegistration.DoesNotExist:
        student = None
        payments = []
    
    context = {
        'student': student,
        'payments': payments,
    }
    return render(request, 'student_portal/payments.html', context)
