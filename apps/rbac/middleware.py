from django.http import JsonResponse, HttpResponseForbidden
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth.models import AnonymousUser
from .models import UserRole, RolePermission
from .utils import check_permission


class RBACMiddleware(MiddlewareMixin):
    """RBAC权限控制中间件"""
    
    # 不需要权限检查的路径
    EXEMPT_PATHS = [
        '/accounts/login/',
        '/accounts/logout/',
        '/static/',
        '/media/',
        '/admin/',
        '/api/auth/',
        '/',  # 仪表盘页面
    ]
    
    def process_request(self, request):
        # 跳过不需要检查的路径
        for path in self.EXEMPT_PATHS:
            if request.path.startswith(path):
                return None
                
        # 未登录用户跳转到登录页
        if isinstance(request.user, AnonymousUser):
            if request.path != reverse('accounts:login'):
                if self._is_ajax_request(request):
                    return JsonResponse({'error': '请先登录'}, status=401)
                return redirect('accounts:login')
            return None
            
        # 超级管理员跳过权限检查
        if request.user.is_superuser:
            return None
            
        # 检查用户权限
        if not self._check_user_permission(request):
            if self._is_ajax_request(request):
                return JsonResponse({'error': '权限不足'}, status=403)
            return HttpResponseForbidden('权限不足')
            
        return None
    
    def _check_user_permission(self, request):
        """检查用户权限"""
        # 获取当前请求的资源和操作
        resource = self._get_resource_from_path(request.path)
        action = self._get_action_from_method(request.method)
        
        # 使用权限检查工具
        return check_permission(request.user, resource, action)
    
    def _get_resource_from_path(self, path):
        """从路径获取资源名称"""
        # 简单的路径解析，实际项目中可能需要更复杂的逻辑
        parts = path.strip('/').split('/')
        if len(parts) > 0:
            return parts[0]
        return 'dashboard'
    
    def _get_action_from_method(self, method):
        """从HTTP方法获取操作类型"""
        method_mapping = {
            'GET': 'read',
            'POST': 'create',
            'PUT': 'update',
            'PATCH': 'update',
            'DELETE': 'delete',
        }
        return method_mapping.get(method.upper(), 'read')
    
    def _is_ajax_request(self, request):
        """检查是否为 AJAX 请求（Django 5.1 兼容）"""
        return (
            request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest' or
            request.content_type == 'application/json' or
            'application/json' in request.META.get('HTTP_ACCEPT', '')
        )
