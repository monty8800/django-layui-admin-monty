import json
import time
from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth.models import AnonymousUser
from .models import OperationLog
from .utils import get_client_ip, get_location_by_ip


class OperationLogMiddleware(MiddlewareMixin):
    """操作日志中间件"""
    
    # 不记录日志的路径
    EXEMPT_PATHS = [
        '/static/',
        '/media/',
        '/favicon.ico',
        '/api/health/',
    ]
    
    # 不记录的HTTP方法
    EXEMPT_METHODS = ['OPTIONS', 'HEAD']
    
    def process_request(self, request):
        # 记录请求开始时间
        request._start_time = time.time()
        
        # 跳过不需要记录的请求
        for path in self.EXEMPT_PATHS:
            if request.path.startswith(path):
                request._skip_log = True
                return None
                
        if request.method in self.EXEMPT_METHODS:
            request._skip_log = True
            return None
            
        request._skip_log = False
        return None
    
    def process_response(self, request, response):
        # 跳过不需要记录的请求
        if getattr(request, '_skip_log', True):
            return response
            
        # 跳过匿名用户的GET请求
        if isinstance(request.user, AnonymousUser) and request.method == 'GET':
            return response
            
        try:
            self._log_operation(request, response)
        except Exception as e:
            # 记录日志失败不应该影响正常响应
            print(f"记录操作日志失败: {e}")
            
        return response
    
    def _log_operation(self, request, response):
        """记录操作日志"""
        # 计算执行时间
        execution_time = int((time.time() - getattr(request, '_start_time', time.time())) * 1000)
        
        # 获取用户信息
        user = request.user if not isinstance(request.user, AnonymousUser) else None
        username = user.username if user else 'anonymous'
        
        # 获取操作类型
        log_type = self._get_log_type(request.method)
        
        # 获取模块名称
        module = self._get_module_name(request.path)
        
        # 获取请求参数
        request_params = self._get_request_params(request)
        
        # 获取响应数据（仅记录部分）
        response_data = self._get_response_data(response)
        
        # 判断是否成功
        is_success = 200 <= response.status_code < 400
        
        # 创建日志记录
        OperationLog.objects.create(
            user=user,
            username=username,
            log_type=log_type,
            module=module,
            description=self._get_description(request, response),
            request_method=request.method,
            request_url=request.get_full_path(),
            request_params=request_params,
            response_data=response_data,
            ip_address=get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            execution_time=execution_time,
            is_success=is_success,
            error_message='' if is_success else f'HTTP {response.status_code}',
            tenant=getattr(request, 'tenant', None)
        )
    
    def _get_log_type(self, method):
        """根据HTTP方法获取日志类型"""
        method_mapping = {
            'POST': 'create',
            'PUT': 'update',
            'PATCH': 'update',
            'DELETE': 'delete',
            'GET': 'other',
        }
        return method_mapping.get(method.upper(), 'other')
    
    def _get_module_name(self, path):
        """从路径获取模块名称"""
        parts = path.strip('/').split('/')
        if len(parts) > 0 and parts[0]:
            return parts[0]
        return 'dashboard'
    
    def _get_request_params(self, request):
        """获取请求参数"""
        params = {}
        
        # GET参数
        if request.GET:
            params['GET'] = dict(request.GET)
            
        # POST参数（排除敏感信息）
        if request.method in ['POST', 'PUT', 'PATCH']:
            try:
                if request.content_type == 'application/json':
                    body = json.loads(request.body.decode('utf-8'))
                    params['JSON'] = self._filter_sensitive_data(body)
                elif request.POST:
                    params['POST'] = self._filter_sensitive_data(dict(request.POST))
            except:
                pass
                
        return json.dumps(params, ensure_ascii=False) if params else ''
    
    def _get_response_data(self, response):
        """获取响应数据（仅记录部分）"""
        # 只记录JSON响应的状态信息
        if response.get('Content-Type', '').startswith('application/json'):
            try:
                content = response.content.decode('utf-8')
                if len(content) < 1000:  # 只记录小于1KB的响应
                    return content
            except:
                pass
        return f"HTTP {response.status_code}"
    
    def _get_description(self, request, response):
        """生成操作描述"""
        method = request.method
        path = request.path
        status = response.status_code
        
        return f"{method} {path} -> {status}"
    
    def _filter_sensitive_data(self, data):
        """过滤敏感数据"""
        if isinstance(data, dict):
            filtered = {}
            for key, value in data.items():
                if any(sensitive in key.lower() for sensitive in ['password', 'token', 'secret', 'key']):
                    filtered[key] = '***'
                else:
                    filtered[key] = value
            return filtered
        return data
