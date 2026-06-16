from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('terms/', views.terms, name='terms'),
    path('privacy/', views.privacy, name='privacy'),
    path('faq/', views.faq_list, name='faq'),
    path('page/<slug:slug>/', views.page_detail, name='page_detail'),
]