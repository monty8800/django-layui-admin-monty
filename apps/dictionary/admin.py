from django.contrib import admin
from .models import DictType, DictItem


@admin.register(DictType)
class DictTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_system', 'is_active')
    list_filter = ('is_system', 'is_active')
    search_fields = ('name', 'code')
    ordering = ('code',)
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'code', 'description', 'is_system')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
    )


@admin.register(DictItem)
class DictItemAdmin(admin.ModelAdmin):
    list_display = ('dict_type', 'label', 'value', 'sort_order', 'is_default', 'is_active')
    list_filter = ('is_default', 'is_active', 'dict_type')
    search_fields = ('label', 'value', 'dict_type__name')
    ordering = ('dict_type', 'sort_order', 'value')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('dict_type', 'label', 'value', 'sort_order', 'is_default')
        }),
        ('样式', {
            'fields': ('css_class', 'list_class')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
    )
