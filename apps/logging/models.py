from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import BaseModel, TenantMixin

User = get_user_model()


class OperationLog(BaseModel, TenantMixin):
    """操作日志"""
    LOG_TYPES = [
        ('login', '登录'),
        ('logout', '退出'),
        ('create', '新增'),
        ('update', '修改'),
        ('delete', '删除'),
        ('export', '导出'),
        ('import', '导入'),
        ('other', '其他'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='操作用户')
    username = models.CharField('用户名', max_length=150, blank=True)
    log_type = models.CharField('操作类型', max_length=20, choices=LOG_TYPES)
    module = models.CharField('操作模块', max_length=100)
    description = models.TextField('操作描述')
    request_method = models.CharField('请求方法', max_length=10, blank=True)
    request_url = models.CharField('请求URL', max_length=500, blank=True)
    request_params = models.TextField('请求参数', blank=True)
    response_data = models.TextField('响应数据', blank=True)
    ip_address = models.GenericIPAddressField('IP地址', blank=True, null=True)
    user_agent = models.TextField('用户代理', blank=True)
    execution_time = models.IntegerField('执行时间(ms)', default=0)
    is_success = models.BooleanField('是否成功', default=True)
    error_message = models.TextField('错误信息', blank=True)
    
    class Meta:
        db_table = 'sys_operation_log'
        verbose_name = '操作日志'
        verbose_name_plural = '操作日志'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.username} - {self.get_log_type_display()} - {self.module}"


class LoginLog(BaseModel, TenantMixin):
    """登录日志"""
    LOGIN_TYPES = [
        ('web', 'Web登录'),
        ('api', 'API登录'),
        ('mobile', '移动端登录'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='用户')
    username = models.CharField('用户名', max_length=150)
    login_type = models.CharField('登录类型', max_length=20, choices=LOGIN_TYPES, default='web')
    ip_address = models.GenericIPAddressField('IP地址')
    user_agent = models.TextField('用户代理', blank=True)
    location = models.CharField('登录地点', max_length=200, blank=True)
    is_success = models.BooleanField('是否成功', default=True)
    failure_reason = models.CharField('失败原因', max_length=200, blank=True)
    
    class Meta:
        db_table = 'sys_login_log'
        verbose_name = '登录日志'
        verbose_name_plural = '登录日志'
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.username} - {self.ip_address} - {'成功' if self.is_success else '失败'}"


class SystemLog(BaseModel):
    """系统日志"""
    LOG_LEVELS = [
        ('DEBUG', 'DEBUG'),
        ('INFO', 'INFO'),
        ('WARNING', 'WARNING'),
        ('ERROR', 'ERROR'),
        ('CRITICAL', 'CRITICAL'),
    ]
    
    level = models.CharField('日志级别', max_length=20, choices=LOG_LEVELS)
    module = models.CharField('模块', max_length=100)
    message = models.TextField('日志消息')
    traceback = models.TextField('错误堆栈', blank=True)
    extra_data = models.JSONField('额外数据', default=dict, blank=True)
    
    class Meta:
        db_table = 'sys_system_log'
        verbose_name = '系统日志'
        verbose_name_plural = '系统日志'
        ordering = ['-created_at']
