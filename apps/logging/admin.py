from django.contrib import admin
from .models import OperationLog, LoginLog, SystemLog


@admin.register(OperationLog)
class OperationLogAdmin(admin.ModelAdmin):
    list_display = ('username', 'log_type', 'module', 'description', 'ip_address', 'is_success', 'created_at')
    list_filter = ('log_type', 'is_success', 'module', 'created_at')
    search_fields = ('username', 'description', 'ip_address')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('操作信息', {
            'fields': ('user', 'username', 'log_type', 'module', 'description')
        }),
        ('请求信息', {
            'fields': ('request_method', 'request_url', 'request_params', 'response_data')
        }),
        ('环境信息', {
            'fields': ('ip_address', 'user_agent', 'execution_time')
        }),
        ('结果', {
            'fields': ('is_success', 'error_message')
        }),
        ('时间', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(LoginLog)
class LoginLogAdmin(admin.ModelAdmin):
    list_display = ('username', 'login_type', 'ip_address', 'location', 'is_success', 'created_at')
    list_filter = ('login_type', 'is_success', 'created_at')
    search_fields = ('username', 'ip_address', 'location')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(SystemLog)
class SystemLogAdmin(admin.ModelAdmin):
    list_display = ('level', 'module', 'message', 'created_at')
    list_filter = ('level', 'module', 'created_at')
    search_fields = ('module', 'message')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
