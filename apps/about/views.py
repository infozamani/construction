from django.shortcuts import render
from django.conf import settings
from .models import AboutContent, CompanyInfo, AboutFeature

def about(request):
    """About page view"""
    
    # دریافت محتوای درباره ما (فقط اولین رکورد فعال)
    about_content = AboutContent.objects.filter(is_active=True).first()
    
    # دریافت اطلاعات شرکت
    company_info = CompanyInfo.objects.first()
    
    # دریافت ویژگی‌ها
    features = AboutFeature.objects.filter(is_active=True, about_content=about_content) if about_content else []
    
    # اگر محتوایی وجود نداشت، محتوای پیش‌فرض ایجاد نکنید
    context = {
        'about_content': about_content,
        'company_info': company_info,
        'features': features,
        'media_url': settings.MEDIA_URL,
    }
    
    return render(request, 'about/about.html', context)