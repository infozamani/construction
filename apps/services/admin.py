from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_features')
    search_fields = ('name', 'description')
    
    def display_features(self, obj):
        """نمایش ویژگی‌های سرویس به صورت خوانا"""
        if obj.features:
            # بررسی نوع داده features
            if isinstance(obj.features, list):
                # اگر لیست است، با کاما جدا کن
                return ', '.join(obj.features[:5]) if obj.features else '-'
           
    display_features.short_description = 'Features (first 3)'