from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.core.models import BaseModel, TenantMixin


class Permission(BaseModel, TenantMixin):
    """权限模型"""
    name = models.CharField('权限名称', max_length=100)
    code = models.CharField('权限编码', max_length=100, unique=True)
    resource = models.CharField('资源', max_length=100)
    action = models.CharField('操作', max_length=50)
    description = models.TextField('描述', blank=True)
    
    class Meta:
        db_table = 'sys_permission'
        verbose_name = '权限'
        verbose_name_plural = '权限管理'
        unique_together = ['resource', 'action']
        
    def __str__(self):
        return f"{self.name} ({self.code})"


class Role(BaseModel, TenantMixin):
    """角色模型"""
    name = models.CharField('角色名称', max_length=100)
    code = models.CharField('角色编码', max_length=100)
    description = models.TextField('描述', blank=True)
    permissions = models.ManyToManyField(
        Permission,
        through='RolePermission',
        verbose_name='权限'
    )
    is_system = models.BooleanField('系统角色', default=False)
    
    class Meta:
        db_table = 'sys_role'
        verbose_name = '角色'
        verbose_name_plural = '角色管理'
        unique_together = ['tenant', 'code']
        
    def __str__(self):
        return self.name


class RolePermission(BaseModel):
    """角色权限关联"""
    role = models.ForeignKey(Role, on_delete=models.CASCADE, verbose_name='角色')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, verbose_name='权限')
    
    class Meta:
        db_table = 'sys_role_permission'
        verbose_name = '角色权限'
        verbose_name_plural = '角色权限'
        unique_together = ['role', 'permission']


class UserRole(BaseModel):
    """用户角色关联"""
    user = models.ForeignKey(
        'accounts.User', 
        on_delete=models.CASCADE, 
        verbose_name='用户'
    )
    role = models.ForeignKey(Role, on_delete=models.CASCADE, verbose_name='角色')
    
    class Meta:
        db_table = 'sys_user_role'
        verbose_name = '用户角色'
        verbose_name_plural = '用户角色'
        unique_together = ['user', 'role']


class DataScope(BaseModel, TenantMixin):
    """数据权限范围"""
    SCOPE_CHOICES = [
        ('all', '全部数据'),
        ('dept', '本部门数据'),
        ('dept_sub', '本部门及子部门数据'),
        ('self', '仅本人数据'),
        ('custom', '自定义数据'),
    ]
    
    role = models.OneToOneField(Role, on_delete=models.CASCADE, verbose_name='角色')
    scope_type = models.CharField('数据范围', max_length=20, choices=SCOPE_CHOICES)
    departments = models.ManyToManyField(
        'accounts.Department',
        blank=True,
        verbose_name='自定义部门'
    )
    
    class Meta:
        db_table = 'sys_data_scope'
        verbose_name = '数据权限'
        verbose_name_plural = '数据权限'
