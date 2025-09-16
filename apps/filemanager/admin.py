from django.contrib import admin
from .models import FileCategory, FileInfo, FileDownloadLog


@admin.register(FileCategory)
class FileCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'parent', 'sort_order', 'is_active')
    list_filter = ('is_active', 'parent')
    search_fields = ('name', 'code')
    ordering = ('sort_order', 'name')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'code', 'parent', 'sort_order')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
    )


@admin.register(FileInfo)
class FileInfoAdmin(admin.ModelAdmin):
    list_display = ('original_name', 'file_type', 'file_size_display', 'uploader', 'download_count', 'is_public', 'created_at')
    list_filter = ('file_type', 'is_public', 'category', 'created_at')
    search_fields = ('original_name', 'file_name', 'uploader__username')
    ordering = ('-created_at',)
    readonly_fields = ('file_size_display', 'md5_hash', 'created_at', 'updated_at')
    
    fieldsets = (
        ('文件信息', {
            'fields': ('original_name', 'file_name', 'file_path', 'file_size', 'file_type', 'mime_type', 'file_ext')
        }),
        ('分类和权限', {
            'fields': ('category', 'uploader', 'is_public')
        }),
        ('统计', {
            'fields': ('download_count', 'md5_hash')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active', 'created_at', 'updated_at')
        }),
    )


@admin.register(FileDownloadLog)
class FileDownloadLogAdmin(admin.ModelAdmin):
    list_display = ('file_info', 'user', 'ip_address', 'created_at')
    list_filter = ('created_at', 'file_info__file_type')
    search_fields = ('file_info__original_name', 'user__username', 'ip_address')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
