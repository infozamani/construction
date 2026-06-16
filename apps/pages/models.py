from django.db import models

class Page(models.Model):
    """Model for static pages like Terms, Privacy, etc."""
    
    PAGE_TYPES = [
        ('terms', 'Terms of Service'),
        ('privacy', 'Privacy Policy'),
        ('about', 'About Us'),
        ('contact', 'Contact Us'),
        ('faq', 'FAQ'),
        ('custom', 'Custom Page'),
    ]
    
    # اطلاعات اصلی
    page_type = models.CharField(max_length=50, choices=PAGE_TYPES, unique=True, verbose_name="نوع صفحه")
    title = models.CharField(max_length=200, verbose_name="عنوان صفحه")
    slug = models.SlugField(max_length=200, blank=True, null=True, verbose_name="اسلاگ")
    
    # محتوا
    content = models.TextField(verbose_name="محتوای صفحه")
    subtitle = models.CharField(max_length=300, blank=True, null=True, verbose_name="زیر عنوان")
    
    # متادیتا
    meta_title = models.CharField(max_length=200, blank=True, null=True, verbose_name="عنوان SEO")
    meta_description = models.TextField(blank=True, null=True, verbose_name="توضیحات SEO")
    meta_keywords = models.CharField(max_length=200, blank=True, null=True, verbose_name="کلمات کلیدی")
    
    # تاریخ‌ها
    effective_date = models.DateField(blank=True, null=True, verbose_name="تاریخ اجرا")
    last_updated = models.DateField(auto_now=True, blank=True, null=True, verbose_name="آخرین بروزرسانی")
    
    # وضعیت
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    show_in_footer = models.BooleanField(default=True, verbose_name="نمایش در فوتر")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")
    
    # تاریخ‌های سیستمی (با auto_now_add)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True, verbose_name="تاریخ بروزرسانی")
    
    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'Page'
        verbose_name_plural = 'Pages'
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        from django.urls import reverse
        if self.page_type == 'terms':
            return reverse('pages:terms')
        elif self.page_type == 'privacy':
            return reverse('pages:privacy')
        elif self.slug:
            return reverse('pages:page_detail', kwargs={'slug': self.slug})
        return f'/{self.page_type}/'


class PageSection(models.Model):
    """Model for sections within a page (for complex pages)"""
    
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='sections')
    title = models.CharField(max_length=200, verbose_name="عنوان بخش")
    content = models.TextField(verbose_name="محتوای بخش")
    icon = models.CharField(max_length=50, blank=True, null=True, verbose_name="آیکون")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    
    class Meta:
        ordering = ['order']
        verbose_name = 'Page Section'
        verbose_name_plural = 'Page Sections'
    
    def __str__(self):
        return f"{self.page.title} - {self.title}"


class FAQ(models.Model):
    """Model for FAQ items"""
    
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='faqs', blank=True, null=True)
    question = models.CharField(max_length=300, verbose_name="سوال")
    answer = models.TextField(verbose_name="پاسخ")
    order = models.IntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    category = models.CharField(max_length=100, blank=True, null=True, verbose_name="دسته‌بندی")
    
    class Meta:
        ordering = ['order', 'question']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
    
    def __str__(self):
        return self.question