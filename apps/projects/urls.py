from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.projects_list, name='projects_list'),
    path('details/<int:pk>/', views.projects_details, name='projects_details_with_id'),
    path('details/', views.projects_details, name='projects_details'),  
]