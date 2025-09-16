from django.contrib.auth.models import AbstractUser
from django.db import models
from apps.core.models import BaseModel, TenantMixin


class User(AbstractUser, BaseModel, TenantMixin):
    """扩展用户模型"""
    phone = models.CharField('手机号', max_length=11, blank=True)
    avatar = models.ImageField('头像', upload_to='avatars/', blank=True)
    department = models.ForeignKey(
        'Department', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        verbose_name='部门'
    )
    position = models.CharField('职位', max_length=100, blank=True)
    employee_id = models.CharField('工号', max_length=50, blank=True, null=True, unique=True)
    last_login_ip = models.GenericIPAddressField('最后登录IP', blank=True, null=True)
    
    class Meta:
        db_table = 'auth_user'
        verbose_name = '用户'
        verbose_name_plural = '用户管理'
        
    def __str__(self):
        return f"{self.username} ({self.get_full_name() or self.email})"


class Department(BaseModel, TenantMixin):
    """部门模型"""
    name = models.CharField('部门名称', max_length=100)
    code = models.CharField('部门编码', max_length=50, unique=True)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        verbose_name='上级部门'
    )
    manager = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='部门负责人',
        related_name='managed_departments'
    )
    sort_order = models.IntegerField('排序', default=0)
    
    class Meta:
        db_table = 'sys_department'
        verbose_name = '部门'
        verbose_name_plural = '部门管理'
        ordering = ['sort_order', 'name']
        
    def __str__(self):
        return self.name


class UserProfile(BaseModel):
    """用户配置"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='用户')
    theme = models.CharField('主题', max_length=20, default='default')
    language = models.CharField('语言', max_length=10, default='zh-hans')
    timezone = models.CharField('时区', max_length=50, default='Asia/Shanghai')
    
    class Meta:
        db_table = 'user_profile'
        verbose_name = '用户配置'
        verbose_name_plural = '用户配置'
