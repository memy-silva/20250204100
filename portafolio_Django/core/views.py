from django.shortcuts import render, redirect
from django.contrib.auth import logout
from .models import Profile, Education, Skill, Project, Experience

def home(request):
    profile = Profile.objects.first()
    education = Education.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experience = Experience.objects.all()
    context = {
        'profile': profile,
        'education': education,
        'skills': skills,
        'projects': projects,
        'experience': experience,
    }
    return render(request, 'index.html', context)

def logout_view(request):
    logout(request)
    return redirect('/')  # antes /home/, agora /