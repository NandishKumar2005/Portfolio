from django.shortcuts import render
from django.http import HttpResponse, Http404
from django.conf import settings
from .models import Profile, Education, SkillCategory, Project, Experience
import os

def home(request):
    profile = Profile.objects.first()
    educations = Education.objects.all()
    skill_categories = SkillCategory.objects.all()
    # Split skills into a list for easier template rendering
    for category in skill_categories:
        category.skills_list = [skill.strip() for skill in category.skills.split(',')]
    
    projects = Project.objects.all()
    experiences = Experience.objects.all()

    context = {
        'profile': profile,
        'educations': educations,
        'skill_categories': skill_categories,
        'projects': projects,
        'experiences': experiences,
    }
    return render(request, 'portfolio/home.html', context)

def download_resume(request):
    file_path = os.path.join(settings.BASE_DIR, 'Nandish_kumar_resume3.pdf')
    if os.path.exists(file_path):
        with open(file_path, 'rb') as fh:
            response = HttpResponse(fh.read(), content_type="application/pdf")
            response['Content-Disposition'] = 'inline; filename=' + os.path.basename(file_path)
            return response
    raise Http404("Resume not found")
