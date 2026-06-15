# apps/main/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'projects', views.ProjectViewSet, basename='project')
router.register(r'services', views.ServiceViewSet, basename='service')
router.register(r'team-members', views.TeamMemberViewSet, basename='team-member')
router.register(r'quote-requests', views.QuoteRequestViewSet, basename='quote-request')

urlpatterns = [
    
    path('', views.home, name='home'), 
    path('api/', include(router.urls)), 
    path('submit-quote/', views.submit_quote, name='submit_quote'),
]