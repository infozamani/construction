from django.shortcuts import render, get_object_or_404
from .models import Service

def services_list(request):
    """View for listing all services"""
    services = Service.objects.all()
    return render(request, 'services_app/services.html', {'services': services})

from django.shortcuts import render, get_object_or_404
from django.conf import settings
from .models import Service
from apps.projects.models import Project

def services_details(request, pk=None):
    """View for service details with related projects"""
    if pk:
        service = get_object_or_404(Service, pk=pk)
    else:
        service = Service.objects.first()
    
    # دریافت پروژه‌های مرتبط با این سرویس (بر اساس category)
    related_projects = Project.objects.filter(category__icontains=service.name.split()[0])[:4]
    
    context = {
        'service': service,
        'related_projects': related_projects,
        'media_url': settings.MEDIA_URL,
        'site_phone': '+1 (555) 892-1567',
    }
    return render(request, 'services_app/services_details.html', context)