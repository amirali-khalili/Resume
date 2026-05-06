from django.shortcuts import render, redirect
from django.contrib import messages
from .models import (
    Profile, Service, Testimonial, Client, Education,
    Experience, Skill, Project, BlogPost, ContactMessage
)


def home(request):
    """Main view that handles all sections of the resume"""
    
    # Get profile data (assuming there's only one profile)
    profile = Profile.objects.first()
    
    # Get all data for different sections
    services = Service.objects.all()
    testimonials = Testimonial.objects.all()
    clients = Client.objects.all()
    education = Education.objects.all()
    experiences = Experience.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    blog_posts = BlogPost.objects.all()
    
    # Handle contact form submission
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        message = request.POST.get('message')
        
        if fullname and email and message:
            ContactMessage.objects.create(
                fullname=fullname,
                email=email,
                message=message
            )
            messages.success(request, 'پیام شما با موفقیت ارسال شد!')
            return redirect('home')
    
    context = {
        'profile': profile,
        'services': services,
        'testimonials': testimonials,
        'clients': clients,
        'education': education,
        'experiences': experiences,
        'skills': skills,
        'projects': projects,
        'blog_posts': blog_posts,
    }
    
    return render(request, 'resume_app/home.html', context)
