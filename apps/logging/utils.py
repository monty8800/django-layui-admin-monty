import requests
from django.core.cache import cache


def get_client_ip(request):
    """获取客户端IP地址"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0].strip()
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def get_location_by_ip(ip_address):
    """根据IP地址获取地理位置"""
    if not ip_address or ip_address in ['127.0.0.1', 'localhost']:
        return '本地'
        
    # 使用缓存避免重复查询
    cache_key = f"ip_location_{ip_address}"
    location = cache.get(cache_key)
    
    if location:
        return location
    
    try:
        # 使用免费的IP地理位置API
        response = requests.get(
            f'http://ip-api.com/json/{ip_address}?lang=zh-CN',
            timeout=3
        )
        
        if response.status_code == 200:
            data = response.json()
            if data['status'] == 'success':
                location = f"{data.get('country', '')} {data.get('regionName', '')} {data.get('city', '')}"
                # 缓存1小时
                cache.set(cache_key, location, 3600)
                return location
    except:
        pass
    
    return '未知'


def log_user_login(user, request, success=True, failure_reason=''):
    """记录用户登录日志"""
    from .models import LoginLog
    
    LoginLog.objects.create(
        user=user if success else None,
        username=user.username if user else request.POST.get('username', ''),
        login_type='web',
        ip_address=get_client_ip(request),
        user_agent=request.META.get('HTTP_USER_AGENT', ''),
        location=get_location_by_ip(get_client_ip(request)),
        is_success=success,
        failure_reason=failure_reason,
        tenant=getattr(request, 'tenant', None)
    )


def log_system_error(level, module, message, traceback='', extra_data=None):
    """记录系统错误日志"""
    from .models import SystemLog
    
    SystemLog.objects.create(
        level=level,
        module=module,
        message=message,
        traceback=traceback,
        extra_data=extra_data or {}
    )
