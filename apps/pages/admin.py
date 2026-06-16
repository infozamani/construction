from django.contrib import admin
from .models import Page, PageSection, FAQ

class PageSectionInline(admin.TabularInline):
    model = PageSection
    extra = 1
    fields = ('title', 'content', 'icon', 'order', 'is_active')
    ordering = ['order']


class FAQInline(admin.TabularInline):
    model = FAQ
    extra = 1
    fields = ('question', 'answer', 'order', 'category', 'is_active')
    ordering = ['order']


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'page_type', 'effective_date', 'is_active', 'show_in_footer', 'order')
    list_filter = ('page_type', 'is_active', 'show_in_footer', 'effective_date')
    search_fields = ('title', 'content', 'meta_title')
    list_editable = ('order', 'is_active', 'show_in_footer')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('page_type', 'title', 'slug', 'subtitle')
        }),
        ('Content', {
            'fields': ('content',),
            'classes': ('wide',)
        }),
        ('SEO & Metadata', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Dates', {
            'fields': ('effective_date',),  # حذف last_updated از اینجا
            'classes': ('wide',)
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active', 'show_in_footer')
        }),
    )
    
    # فیلدهای فقط خواندنی
    readonly_fields = ('last_updated', 'created_at', 'updated_at')  # اضافه کردن این خط
    
    inlines = [PageSectionInline, FAQInline]
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing existing object
            return self.readonly_fields + ('page_type',)
        return self.readonly_fields


@admin.register(PageSection)
class PageSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'page', 'order', 'is_active')
    list_filter = ('is_active', 'page')
    list_editable = ('order', 'is_active')
    search_fields = ('title', 'content')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'order', 'is_active')
    list_filter = ('is_active', 'category')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')