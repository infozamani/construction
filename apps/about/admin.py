from django.contrib import admin
from .models import AboutContent, AboutFeature, CompanyInfo

class AboutFeatureInline(admin.TabularInline):
    model = AboutFeature
    extra = 1
    fields = ('title', 'description', 'icon', 'order', 'is_active')
    ordering = ['order']


@admin.register(AboutContent)
class AboutContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'updated_at')
    list_editable = ('is_active',)
    fieldsets = (
        ('Main Content', {
            'fields': ('title', 'subtitle', 'lead_text', 'description')
        }),
        ('Images', {
            'fields': ('main_image', 'overlay_image'),
            'classes': ('wide',)
        }),
        ('Statistics & Certifications', {
            'fields': ('statistics', 'certifications'),
            'description': 'Statistics format: [{"number": "25+", "label": "Years Experience"}, ...]<br>Certifications format: [{"image": "badge-4.webp", "alt": "ISO Certification"}, ...]'
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )
    inlines = [AboutFeatureInline]


@admin.register(AboutFeature)
class AboutFeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'about_content', 'order', 'is_active')
    list_filter = ('is_active', 'about_content')
    list_editable = ('order', 'is_active')
    search_fields = ('title', 'description')


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'phone', 'email')
    fieldsets = (
        ('Company Information', {
            'fields': ('company_name', 'logo', 'footer_text')
        }),
        ('Contact Information', {
            'fields': ('address', 'phone', 'email')
        }),
        ('Social Media', {
            'fields': ('twitter', 'facebook', 'instagram', 'linkedin'),
            'classes': ('wide',)
        }),
    )