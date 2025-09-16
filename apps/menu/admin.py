from django.contrib import admin
from .models import Menu, RoleMenu


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('title', 'name', 'menu_type', 'parent', 'sort_order', 'is_hidden', 'is_active')
    list_filter = ('menu_type', 'is_hidden', 'is_active', 'parent')
    search_fields = ('name', 'title', 'path')
    ordering = ('sort_order', 'name')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'title', 'menu_type', 'parent', 'sort_order')
        }),
        ('路由配置', {
            'fields': ('path', 'component', 'redirect', 'permission_code')
        }),
        ('显示配置', {
            'fields': ('icon', 'is_hidden', 'is_cache', 'is_affix')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
    )


@admin.register(RoleMenu)
class RoleMenuAdmin(admin.ModelAdmin):
    list_display = ('role', 'menu', 'is_active')
    list_filter = ('is_active', 'role', 'menu__menu_type')
    search_fields = ('role__name', 'menu__title')
    ordering = ('role', 'menu')
