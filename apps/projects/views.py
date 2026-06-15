from django.shortcuts import render, get_object_or_404
from .models import Project

def projects_list(request):
    """View for listing all projects"""
    projects = Project.objects.all()
    return render(request, 'projects_app/projects.html', {'projects': projects})

def projects_details(request, pk=None):
    """View for project details"""
    if pk:
        project = get_object_or_404(Project, pk=pk)
    else:
        project = Project.objects.first()
    return render(request, 'projects_app/project-details.html', {'project': project})