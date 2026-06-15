from django.shortcuts import render, redirect
from django.conf import settings
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import TeamMember, QuoteRequest
from apps.projects.models import Project   
from apps.services.models import Service
from .serializers import (
    ProjectSerializer,
    ServiceSerializer,
    TeamMemberSerializer,
    QuoteRequestSerializer,
)
from django.contrib import messages


# ------------------ Template Views (for page HTML) ------------------

def media_admin(request):
    """Add MEDIA_URL to template context"""
    return {"media_url": settings.MEDIA_URL}


def home(request):
    """Home page view - این تابع صفحه اصلی را نمایش می‌دهد"""
    # دریافت پروژه‌ها از دیتابیس
    projects = Project.objects.all()[:6]  # 6 پروژه آخر
    services = Service.objects.all()
    team_members = TeamMember.objects.all()
    
    # دیباگ: چاپ تعداد پروژه‌ها در کنسول
    print(f"=== Home view called ===")
    print(f"Number of projects: {projects.count()}")
    for project in projects:
        print(f"Project: {project.title}, Status: {project.status}")
    
    context = {
        'projects': projects,
        'services': services,
        'team_members': team_members,
        'media_url': settings.MEDIA_URL,  # اضافه کردن media_url
    }
    return render(request, 'main_app/index.html', context)


# -------------------------- DRF ViewSets --------------------------

class ProjectViewSet(viewsets.ModelViewSet):
    """API for Projects"""
    queryset = Project.objects.all().order_by('-created_at')
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]  
    filterset_fields = ['category', 'status']


class ServiceViewSet(viewsets.ModelViewSet):
    """API for Services"""
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [IsAuthenticated]


class TeamMemberViewSet(viewsets.ModelViewSet):
    """API for Team Members"""
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [IsAuthenticated]


class QuoteRequestViewSet(viewsets.ModelViewSet):
    """API for Quote Requests - Allow unauthenticated creation"""
    queryset = QuoteRequest.objects.all().order_by('-created_at')
    serializer_class = QuoteRequestSerializer
    permission_classes = [AllowAny]  

    def perform_create(self, serializer):
        """Assign authenticated user if available"""
        if self.request.user.is_authenticated:
            serializer.save(user=self.request.user)
        else:
            serializer.save(user=None)


def submit_quote(request):
    """Handle quote request form submission"""
    if request.method == 'POST':
        quote = QuoteRequest(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            project_type=request.POST.get('project_type'),
            details=request.POST.get('details'),
        )
        
        if request.user.is_authenticated:
            quote.user = request.user
            
        quote.save()
        messages.success(request, 'Your quote request has been sent successfully!')
        return redirect('home')
    
    return redirect('home')