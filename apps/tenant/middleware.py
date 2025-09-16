from django.http import Http404
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.deprecation import MiddlewareMixin
from .models import Tenant, Domain


class TenantMiddleware(MiddlewareMixin):
    """多租户中间件"""
    
    def process_request(self, request):
        # 获取当前域名
        host = request.get_host().split(':')[0]  # 移除端口号
        
        # 跳过管理后台和静态文件
        if request.path.startswith('/admin/') or request.path.startswith('/static/'):
            return None
            
        try:
            # 查找对应的租户
            domain = Domain.objects.select_related('tenant').get(
                domain=host, 
                is_active=True,
                tenant__is_active=True
            )
            request.tenant = domain.tenant
        except Domain.DoesNotExist:
            # 如果是开发环境，使用默认租户
            if host in ['localhost', '127.0.0.1', '0.0.0.0']:
                try:
                    request.tenant = Tenant.objects.filter(is_active=True).first()
                except Tenant.DoesNotExist:
                    request.tenant = None
            else:
                raise Http404("租户不存在")
        
        return None
