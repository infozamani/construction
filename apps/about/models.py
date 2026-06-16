from django.db import models

class AboutContent(models.Model):
    """Model for about page content"""
    
    # بخش اصلی
    title = models.CharField(max_length=200, default="Building Excellence Since 1995", verbose_name="عنوان اصلی")
    subtitle = models.CharField(max_length=300, blank=True, null=True, verbose_name="زیر عنوان")
    description = models.TextField(verbose_name="توضیحات اصلی")
    lead_text = models.TextField(blank=True, null=True, verbose_name="متن لید (برجسته)")
    
    # تصاویر
    main_image = models.ImageField(upload_to='about/', blank=True, null=True, verbose_name="تصویر اصلی")
    overlay_image = models.ImageField(upload_to='about/', blank=True, null=True, verbose_name="تصویر رویی")
    
    # آمارها (به صورت JSON)
    statistics = models.JSONField(default=list, verbose_name="آمارها")
    # مثال: [{"number": "25+", "label": "Years Experience"}, ...]
    
    # گواهی‌نامه‌ها (به صورت JSON با مسیر تصاویر)
    certifications = models.JSONField(default=list, verbose_name="گواهی‌نامه‌ها")
    # مثال: [{"image": "badge-4.webp", "alt": "ISO Certification"}, ...]
    
    # SEO
    meta_title = models.CharField(max_length=200, blank=True, null=True, verbose_name="عنوان SEO")
    meta_description = models.TextField(blank=True, null=True, verbose_name="توضیحات SEO")
    
    # وضعیت
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاریخ بروزرسانی")
    
    class Meta:
        verbose_name = 'About Content'
        verbose_name_plural = 'About Content'
    
    def __str__(self):
        return self.title
    
    def get_statistics_list(self):
        """بازگرداندن لیست آمارها"""
        if isinstance(self.statistics, list):
            return self.statistics
        return []
    
    def get_certifications_list(self):
        """بازگرداندن لیست گواهی‌نامه‌ها"""
        if isinstance(self.certifications, list):
            return self.certifications
        return []


class AboutFeature(models.Model):
    """Model for features/section highlights"""
    about_content = models.ForeignKey(AboutContent, on_delete=models.CASCADE, related_name='features')
    title = models.CharField(max_length=200, verbose_name="عنوان")
    description = models.TextField(verbose_name="توضیحات")
    icon = models.CharField(max_length=50, default="bi-building", verbose_name="آیکون")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    
    class Meta:
        ordering = ['order']
        verbose_name = 'About Feature'
        verbose_name_plural = 'About Features'
    
    def __str__(self):
        return self.title


class CompanyInfo(models.Model):
    """Model for company contact information"""
    company_name = models.CharField(max_length=200, default="Constructo", verbose_name="نام شرکت")
    address = models.TextField(verbose_name="آدرس")
    phone = models.CharField(max_length=50, verbose_name="تلفن")
    email = models.EmailField(verbose_name="ایمیل")
    
    # شبکه‌های اجتماعی
    twitter = models.URLField(blank=True, null=True, verbose_name="Twitter")
    facebook = models.URLField(blank=True, null=True, verbose_name="Facebook")
    instagram = models.URLField(blank=True, null=True, verbose_name="Instagram")
    linkedin = models.URLField(blank=True, null=True, verbose_name="LinkedIn")
    
    # لوگو
    logo = models.ImageField(upload_to='about/', blank=True, null=True, verbose_name="لوگو")
    footer_text = models.TextField(blank=True, null=True, verbose_name="متن فوتر")
    
    class Meta:
        verbose_name = 'Company Info'
        verbose_name_plural = 'Company Info'
    
    def __str__(self):
        return self.company_name
    
    def save(self, *args, **kwargs):
        # فقط یک رکورد مجاز است
        if not self.pk and CompanyInfo.objects.exists():
            raise ValueError("There can only be one CompanyInfo instance")
        super().save(*args, **kwargs)