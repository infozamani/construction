from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.services_list, name='services_list'),
    path('details/', views.services_details, name='services_details'),
    path('details/<int:pk>/', views.services_details, name='services_details_with_id'),
]