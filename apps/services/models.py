from django.db import models

class Service(models.Model):
    """Model for services offered by the company"""
    name = models.CharField(max_length=200)
    description = models.TextField()
    features = models.JSONField(default=list)
    
   
    full_description = models.TextField(blank=True, null=True, help_text="توضیحات کامل برای صفحه جزئیات")
    icon = models.CharField(max_length=50, blank=True, null=True, default='bi-building', help_text="کلاس آیکون Bootstrap")
    projects_count = models.CharField(max_length=50, blank=True, null=True, default='100+')
    experience_years = models.CharField(max_length=50, blank=True, null=True, default='25')
    duration = models.CharField(max_length=100, blank=True, null=True, default='6-18 months')
    investment = models.CharField(max_length=100, blank=True, null=True, default='$50k - $2M+')
    permit_support = models.CharField(max_length=100, blank=True, null=True, default='Included')
    warranty = models.CharField(max_length=100, blank=True, null=True, default='10 years')
    cta_text = models.TextField(blank=True, null=True, default='Contact us for a free consultation and quote.')
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    order = models.IntegerField(default=0, help_text="ترتیب نمایش")
    is_featured = models.BooleanField(default=False, help_text="نمایش به عنوان سرویس ویژه")
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Service'
        verbose_name_plural = 'Services'

    def __str__(self):
        return self.name