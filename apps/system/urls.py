from django.urls import path
from . import views

urlpatterns = [
    # 仪表盘
    path('', views.dashboard, name='dashboard'),
    
    # API 接口
    path('api/dashboard/stats/', views.dashboard_stats, name='dashboard_stats'),
    path('api/dashboard/login-trend/', views.login_trend, name='login_trend'),
    path('api/operation-logs/', views.operation_logs_api, name='operation_logs_api'),
    
    # 用户管理
    path('system/users/', views.user_list, name='user_list'),
    path('system/departments/', views.department_list, name='department_list'),
    
    # 权限管理
    path('system/roles/', views.role_list, name='role_list'),
    path('system/permissions/', views.permission_list, name='permission_list'),
    path('system/menus/', views.menu_list, name='menu_list'),
    
    # 文件管理
    path('system/files/', views.file_list, name='file_list'),
    path('system/file-categories/', views.file_category_list, name='file_category_list'),
    
    # 日志管理
    path('system/operation-logs/', views.operation_log_list, name='operation_log_list'),
    path('system/login-logs/', views.login_log_list, name='login_log_list'),
    path('system/system-logs/', views.system_log_list, name='system_log_list'),
    
    # 系统设置
    path('system/dictionaries/', views.dictionary_list, name='dictionary_list'),
    path('system/tenants/', views.tenant_list, name='tenant_list'),
    path('system/generator/', views.generator_list, name='generator_list'),
]
