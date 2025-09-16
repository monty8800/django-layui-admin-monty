from django.contrib import admin
from .models import Permission, Role, RolePermission, UserRole, DataScope
from apps.core.admin import BaseAdmin, TenantAwareAdmin


@admin.register(Permission)
class PermissionAdmin(TenantAwareAdmin):
    list_display = ('name', 'code', 'resource', 'action', 'colored_is_active')
    list_filter = ('resource', 'action', 'is_active', 'created_at')
    search_fields = ('name', 'code', 'resource')
    ordering = ('resource', 'action')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'code', 'resource', 'action', 'description')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Role)
class RoleAdmin(TenantAwareAdmin):
    list_display = ('name', 'code', 'is_system', 'colored_is_active')
    list_filter = ('is_system', 'is_active', 'created_at')
    search_fields = ('name', 'code')
    ordering = ('name',)
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'code', 'description', 'is_system')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )


@admin.register(RolePermission)
class RolePermissionAdmin(BaseAdmin):
    list_display = ('role', 'permission', 'colored_is_active')
    list_filter = ('is_active', 'role', 'permission__resource', 'created_at')
    search_fields = ('role__name', 'permission__name')
    ordering = ('role', 'permission')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('role', 'permission')
        }),
        ('其他', {
            'fields': ('remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )


@admin.register(UserRole)
class UserRoleAdmin(BaseAdmin):
    list_display = ('user', 'role', 'colored_is_active')
    list_filter = ('is_active', 'role', 'created_at')
    search_fields = ('user__username', 'role__name')
    ordering = ('user', 'role')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('user', 'role')
        }),
        ('其他', {
            'fields': ('remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )


@admin.register(DataScope)
class DataScopeAdmin(BaseAdmin):
    list_display = ('role', 'scope_type', 'colored_is_active')
    list_filter = ('scope_type', 'is_active', 'created_at')
    search_fields = ('role__name',)
    filter_horizontal = ('departments',)
    
    fieldsets = (
        ('基本信息', {
            'fields': ('role', 'scope_type', 'departments')
        }),
        ('其他', {
            'fields': ('remark', 'is_active')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )
