from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Department, UserProfile
from apps.core.admin import BaseAdmin, TenantAwareAdmin, BaseUserAdminMixin


@admin.register(User)
class UserAdmin(BaseUserAdminMixin, BaseUserAdmin):
    list_display = ('id','username', 'email', 'first_name', 'last_name', 'department', 'position', 'is_staff', 'colored_is_active')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'department', 'date_joined')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'employee_id')
    ordering = ('username',)
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('扩展信息', {
            'fields': ('phone', 'avatar', 'department', 'position', 'employee_id', 'last_login_ip')
        }),
    )


@admin.register(Department)
class DepartmentAdmin(TenantAwareAdmin):
    list_display = ('name', 'code', 'parent', 'manager', 'sort_order', 'colored_is_active')
    list_filter = ('is_active', 'parent', 'created_at')
    search_fields = ('name', 'code')
    ordering = ('sort_order', 'name')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'code', 'parent', 'manager', 'sort_order')
        }),
        ('其他', {
            'fields': ('remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )


@admin.register(UserProfile)
class UserProfileAdmin(BaseAdmin):
    list_display = ('user', 'theme', 'language', 'timezone', 'colored_is_active')
    list_filter = ('theme', 'language', 'is_active', 'created_at')
    search_fields = ('user__username',)
    
    fieldsets = (
        ('用户配置', {
            'fields': ('user', 'theme', 'language', 'timezone')
        }),
        ('其他', {
            'fields': ('remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )
