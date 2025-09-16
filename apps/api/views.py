from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
import secrets
import string

from .serializers import (
    UserSerializer, DepartmentSerializer, RoleSerializer, PermissionSerializer,
    FileInfoSerializer, FileCategorySerializer, OperationLogSerializer,
    LoginLogSerializer, SystemLogSerializer, DictTypeSerializer, 
    DictItemSerializer, TenantSerializer
)
from apps.accounts.models import Department
from apps.rbac.models import Role, Permission
from apps.filemanager.models import FileInfo, FileCategory
from apps.logging.models import OperationLog, LoginLog, SystemLog
from apps.dictionary.models import DictType, DictItem
from apps.tenant.models import Tenant

User = get_user_model()


class UserViewSet(viewsets.ModelViewSet):
    """用户管理API"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        queryset = User.objects.select_related('department').all()
        
        # 搜索过滤
        username = self.request.query_params.get('username')
        email = self.request.query_params.get('email')
        department = self.request.query_params.get('department')
        
        if username:
            queryset = queryset.filter(username__icontains=username)
        if email:
            queryset = queryset.filter(email__icontains=email)
        if department:
            queryset = queryset.filter(department_id=department)
            
        return queryset.order_by('-date_joined')
    
    def list(self, request, *args, **kwargs):
        """重写列表方法，返回Layui表格格式"""
        queryset = self.filter_queryset(self.get_queryset())
        
        # 分页
        page = int(request.query_params.get('page', 1))
        limit = int(request.query_params.get('limit', 15))
        offset = (page - 1) * limit
        
        total = queryset.count()
        users = queryset[offset:offset + limit]
        
        serializer = self.get_serializer(users, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': total,
            'data': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def reset_password(self, request, pk=None):
        """重置用户密码"""
        user = self.get_object()
        
        # 生成随机密码
        password = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(8))
        user.set_password(password)
        user.save()
        
        return Response({
            'code': 0,
            'msg': '密码重置成功',
            'password': password
        })
    
    def destroy(self, request, *args, **kwargs):
        """删除单个用户"""
        user = self.get_object()
        
        # 不能删除超级管理员
        if user.is_superuser:
            return Response({
                'code': 1,
                'msg': '不能删除超级管理员'
            })
        
        user.delete()
        
        return Response({
            'code': 0,
            'msg': '删除成功'
        })
    
    @action(detail=False, methods=['post'])
    def batch_delete(self, request):
        """批量删除用户"""
        ids = request.data.get('ids', [])
        if not ids:
            return Response({
                'code': 1,
                'msg': '请选择要删除的用户'
            })
        
        # 不能删除超级管理员
        superusers = User.objects.filter(id__in=ids, is_superuser=True)
        if superusers.exists():
            return Response({
                'code': 1,
                'msg': '不能删除超级管理员'
            })
        
        User.objects.filter(id__in=ids).delete()
        
        return Response({
            'code': 0,
            'msg': '删除成功'
        })


class DepartmentViewSet(viewsets.ModelViewSet):
    """部门管理API"""
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """返回Layui表格格式"""
        queryset = self.get_queryset().select_related('parent', 'manager').order_by('sort_order', 'name')
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': queryset.count(),
            'data': serializer.data
        })


class RoleViewSet(viewsets.ModelViewSet):
    """角色管理API"""
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """返回Layui表格格式"""
        queryset = self.get_queryset().prefetch_related('permissions').order_by('name')
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': queryset.count(),
            'data': serializer.data
        })


class PermissionViewSet(viewsets.ModelViewSet):
    """权限管理API"""
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """返回Layui表格格式"""
        queryset = self.get_queryset().order_by('resource', 'action')
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': queryset.count(),
            'data': serializer.data
        })


class FileInfoViewSet(viewsets.ModelViewSet):
    """文件管理API"""
    queryset = FileInfo.objects.all()
    serializer_class = FileInfoSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """返回Layui表格格式"""
        queryset = self.get_queryset().select_related('category', 'uploader').order_by('-created_at')
        
        # 分页
        page = int(request.query_params.get('page', 1))
        limit = int(request.query_params.get('limit', 15))
        offset = (page - 1) * limit
        
        total = queryset.count()
        files = queryset[offset:offset + limit]
        
        serializer = self.get_serializer(files, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': total,
            'data': serializer.data
        })


class FileCategoryViewSet(viewsets.ModelViewSet):
    """文件分类API"""
    queryset = FileCategory.objects.all()
    serializer_class = FileCategorySerializer
    permission_classes = [IsAuthenticated]


class OperationLogViewSet(viewsets.ReadOnlyModelViewSet):
    """操作日志API"""
    queryset = OperationLog.objects.all()
    serializer_class = OperationLogSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """返回Layui表格格式"""
        queryset = self.get_queryset().select_related('user').order_by('-created_at')
        
        # 分页
        page = int(request.query_params.get('page', 1))
        limit = int(request.query_params.get('limit', 10))
        offset = (page - 1) * limit
        
        total = queryset.count()
        logs = queryset[offset:offset + limit]
        
        serializer = self.get_serializer(logs, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': total,
            'data': serializer.data
        })


class LoginLogViewSet(viewsets.ReadOnlyModelViewSet):
    """登录日志API"""
    queryset = LoginLog.objects.all()
    serializer_class = LoginLogSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """返回Layui表格格式"""
        queryset = self.get_queryset().order_by('-created_at')
        
        # 分页
        page = int(request.query_params.get('page', 1))
        limit = int(request.query_params.get('limit', 15))
        offset = (page - 1) * limit
        
        total = queryset.count()
        logs = queryset[offset:offset + limit]
        
        serializer = self.get_serializer(logs, many=True)
        
        return Response({
            'code': 0,
            'msg': '',
            'count': total,
            'data': serializer.data
        })


class SystemLogViewSet(viewsets.ReadOnlyModelViewSet):
    """系统日志API"""
    queryset = SystemLog.objects.all()
    serializer_class = SystemLogSerializer
    permission_classes = [IsAuthenticated]


class DictTypeViewSet(viewsets.ModelViewSet):
    """字典类型API"""
    queryset = DictType.objects.all()
    serializer_class = DictTypeSerializer
    permission_classes = [IsAuthenticated]


class DictItemViewSet(viewsets.ModelViewSet):
    """字典项API"""
    queryset = DictItem.objects.all()
    serializer_class = DictItemSerializer
    permission_classes = [IsAuthenticated]


class TenantViewSet(viewsets.ModelViewSet):
    """租户管理API"""
    queryset = Tenant.objects.all()
    serializer_class = TenantSerializer
    permission_classes = [IsAuthenticated]
