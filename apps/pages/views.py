from django.shortcuts import render, get_object_or_404
from django.conf import settings
from .models import Page, FAQ

def terms(request):
    """Terms of Service page view"""
    page = get_object_or_404(Page, page_type='terms', is_active=True)
    context = {
        'page': page,
        'media_url': settings.MEDIA_URL,
    }
    return render(request, 'pages/terms.html', context)


def privacy(request):
    """Privacy Policy page view"""
    page = get_object_or_404(Page, page_type='privacy', is_active=True)
    context = {
        'page': page,
        'media_url': settings.MEDIA_URL,
    }
    return render(request, 'pages/privacy.html', context)


def page_detail(request, slug):
    """Generic page detail view"""
    page = get_object_or_404(Page, slug=slug, is_active=True)
    context = {
        'page': page,
        'media_url': settings.MEDIA_URL,
    }
    return render(request, 'pages/page_detail.html', context)

def faq_list(request):
    """FAQ page view"""
    faqs = FAQ.objects.filter(is_active=True).order_by('order')
    
    # دریافت دسته‌بندی‌های منحصر‌به‌فرد و حذف فضاهای خالی
    categories = FAQ.objects.filter(is_active=True) \
        .exclude(category__isnull=True) \
        .exclude(category='') \
        .values_list('category', flat=True) \
        .distinct()
    
    # پاکسازی دسته‌بندی‌ها
    categories = [cat.strip() for cat in categories if cat and cat.strip()]
    categories = list(dict.fromkeys(categories))  # حذف تکراری‌ها
    
    context = {
        'faqs': faqs,
        'categories': categories,
        'media_url': settings.MEDIA_URL,
    }
    return render(request, 'pages/faq.html', context)
def custom_404(request, exception=None):
    """Custom 404 error page"""
    context = {
        'media_url': settings.MEDIA_URL,
    }
    return render(request, 'pages/404.html', context, status=404)