from django.urls import path
from django.views.generic import TemplateView
from .views import (
    RegisterView, VerifyOTPView, LoginView,
    ProfileAPIView, ProfileView, DashboardView,
    ContactPageView, LogoutView, ContactView
)

urlpatterns = [
    # ============ API Endpoints ============
    path('register/', RegisterView.as_view(), name='api-register'),
    path('verify/', VerifyOTPView.as_view(), name='api-verify'),
    path('login/', LoginView.as_view(), name='api-login'),
    path('profile/api/', ProfileAPIView.as_view(), name='api-profile'),
    path('contact-api/', ContactView.as_view(), name='api-contact'),  # تغییر: contact -> contact-api
    path('logout/', LogoutView.as_view(), name='api-logout'),
    
    # ============ HTML Pages ============
    path('contact/', ContactPageView.as_view(), name='contact-page'),  # صفحه HTML تماس
    path('register-page/', TemplateView.as_view(template_name='auth/register.html'), name='register-page'),
    path('verify-page/', TemplateView.as_view(template_name='auth/verify.html'), name='verify-page'),
    path('login-page/', TemplateView.as_view(template_name='auth/login.html'), name='login-page'),
    path('profile/', ProfileView.as_view(), name='profile-page'),
    path('dashboard/', DashboardView.as_view(), name='dashboard-page'),
]