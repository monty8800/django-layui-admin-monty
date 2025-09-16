from django.contrib import admin
from .models import Tenant, Domain, TenantConfig


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'contact_name', 'max_users', 'expire_date', 'is_active')
    list_filter = ('is_active', 'expire_date')
    search_fields = ('name', 'code', 'contact_name', 'contact_email')
    ordering = ('name',)
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'code', 'logo')
        }),
        ('联系信息', {
            'fields': ('contact_name', 'contact_phone', 'contact_email', 'address')
        }),
        ('配置', {
            'fields': ('max_users', 'expire_date')
        }),
        ('其他', {
            'fields': ('remark', 'is_active')
        }),
    )


@admin.register(Domain)
class DomainAdmin(admin.ModelAdmin):
    list_display = ('domain', 'tenant', 'is_primary', 'is_active')
    list_filter = ('is_primary', 'is_active', 'tenant')
    search_fields = ('domain', 'tenant__name')
    ordering = ('domain',)


@admin.register(TenantConfig)
class TenantConfigAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'config_key', 'config_type', 'is_active')
    list_filter = ('config_type', 'is_active', 'tenant')
    search_fields = ('config_key', 'tenant__name')
    ordering = ('tenant', 'config_key')
