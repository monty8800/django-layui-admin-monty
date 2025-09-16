from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count
from django.utils import timezone
from datetime import datetime, timedelta
from apps.accounts.models import User
from apps.rbac.models import Role
from apps.filemanager.models import FileInfo
from apps.logging.models import LoginLog, OperationLog


def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def dashboard_stats(request):
    """仪表盘统计数据API"""
    try:
        # 统计用户数量
        user_count = User.objects.filter(is_active=True).count()
        
        # 统计角色数量
        role_count = Role.objects.filter(is_active=True).count()
        
        # 统计文件数量
        file_count = FileInfo.objects.filter(is_active=True).count()
        
        # 统计今日登录数量
        today = timezone.now().date()
        today_login = LoginLog.objects.filter(
            created_at__date=today,
            is_success=True
        ).count()
        
        return JsonResponse({
            'user_count': user_count,
            'role_count': role_count,
            'file_count': file_count,
            'today_login': today_login
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required
def login_trend(request):
    """登录趋势数据API"""
    try:
        # 获取最近7天的登录数据
        end_date = timezone.now().date()
        start_date = end_date - timedelta(days=6)
        
        dates = []
        counts = []
        
        for i in range(7):
            current_date = start_date + timedelta(days=i)
            dates.append(current_date.strftime('%m-%d'))
            
            daily_count = LoginLog.objects.filter(
                created_at__date=current_date,
                is_success=True
            ).count()
            counts.append(daily_count)
        
        return JsonResponse({
            'dates': dates,
            'counts': counts
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required
def operation_logs_api(request):
    """操作日志API"""
    try:
        page = int(request.GET.get('page', 1))
        limit = int(request.GET.get('limit', 10))
        
        # 计算偏移量
        offset = (page - 1) * limit
        
        # 获取操作日志
        logs = OperationLog.objects.select_related('user').order_by('-created_at')
        total = logs.count()
        logs = logs[offset:offset + limit]
        
        # 格式化数据
        data = []
        for log in logs:
            data.append({
                'username': log.username or (log.user.username if log.user else '系统'),
                'module': log.module,
                'description': log.description,
                'ip_address': log.ip_address,
                'is_success': log.is_success,
                'created_at': log.created_at.isoformat()
            })
        
        return JsonResponse({
            'code': 0,
            'msg': '',
            'count': total,
            'data': data
        })
    except Exception as e:
        return JsonResponse({
            'code': 1,
            'msg': str(e),
            'count': 0,
            'data': []
        })


# 用户管理视图
@login_required
def user_list(request):
    """用户列表页面"""
    return render(request, 'system/users/list.html')


@login_required
def department_list(request):
    """部门列表页面"""
    return render(request, 'system/departments/list.html')


# 权限管理视图
@login_required
def role_list(request):
    """角色列表页面"""
    return render(request, 'system/roles/list.html')


@login_required
def permission_list(request):
    """权限列表页面"""
    return render(request, 'system/permissions/list.html')


@login_required
def menu_list(request):
    """菜单列表页面"""
    return render(request, 'system/menus/list.html')


# 文件管理视图
@login_required
def file_list(request):
    """文件列表页面"""
    return render(request, 'system/files/list.html')


@login_required
def file_category_list(request):
    """文件分类页面"""
    return render(request, 'system/file_categories/list.html')


# 日志管理视图
@login_required
def operation_log_list(request):
    """操作日志页面"""
    return render(request, 'system/logs/operation.html')


@login_required
def login_log_list(request):
    """登录日志页面"""
    return render(request, 'system/logs/login.html')


@login_required
def system_log_list(request):
    """系统日志页面"""
    return render(request, 'system/logs/system.html')


# 系统设置视图
@login_required
def dictionary_list(request):
    """数据字典页面"""
    return render(request, 'system/dictionaries/list.html')


@login_required
def tenant_list(request):
    """租户管理页面"""
    return render(request, 'system/tenants/list.html')


@login_required
def generator_list(request):
    """代码生成器页面"""
    return render(request, 'system/generator/list.html')
