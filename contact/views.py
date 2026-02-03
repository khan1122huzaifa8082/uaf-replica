from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage, Department, FAQ

def contact_page(request):
    """Contact page"""
    departments = Department.objects.all()
    faqs = FAQ.objects.filter(is_active=True)[:5]
    
    context = {
        'departments': departments,
        'faqs': faqs,
    }
    return render(request, 'contact/contact.html', context)

def send_message(request):
    """Handle contact form submission"""
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone', ''),
            subject=request.POST.get('subject'),
            category=request.POST.get('category', 'general'),
            message=request.POST.get('message'),
        )
        messages.success(request, 'Your message has been sent successfully!')
        return redirect('contact:page')
    
    return redirect('contact:page')

def departments_list(request):
    """List all departments"""
    departments = Department.objects.all()
    
    context = {'departments': departments}
    return render(request, 'contact/departments.html', context)

def faq_list(request):
    """FAQ page"""
    faqs = FAQ.objects.filter(is_active=True)
    
    # Filter by category
    category = request.GET.get('category')
    if category:
        faqs = faqs.filter(category=category)
    
    # Get categories
    categories = FAQ.objects.filter(is_active=True).values_list('category', flat=True).distinct()
    
    context = {
        'faqs': faqs,
        'categories': categories,
    }
    return render(request, 'contact/faq.html', context)
