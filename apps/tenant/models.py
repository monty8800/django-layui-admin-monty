from django.db import models
from apps.core.models import BaseModel


class Tenant(BaseModel):
    """租户模型"""
    name = models.CharField('租户名称', max_length=100)
    code = models.CharField('租户编码', max_length=50, unique=True)
    domain = models.CharField('域名', max_length=100, unique=True)
    logo = models.ImageField('Logo', upload_to='tenant/logos/', blank=True)
    contact_name = models.CharField('联系人', max_length=50, blank=True)
    contact_phone = models.CharField('联系电话', max_length=20, blank=True)
    contact_email = models.EmailField('联系邮箱', blank=True)
    address = models.TextField('地址', blank=True)
    expire_date = models.DateTimeField('到期时间', null=True, blank=True)
    max_users = models.IntegerField('最大用户数', default=100)
    
    class Meta:
        db_table = 'sys_tenant'
        verbose_name = '租户'
        verbose_name_plural = '租户管理'
        
    def __str__(self):
        return self.name


class Domain(BaseModel):
    """域名模型"""
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, verbose_name='租户', related_name='domains')
    domain = models.CharField('域名', max_length=100, unique=True)
    is_primary = models.BooleanField('主域名', default=False)
    
    class Meta:
        db_table = 'sys_domain'
        verbose_name = '域名'
        verbose_name_plural = '域名管理'
        
    def __str__(self):
        return self.domain


class TenantConfig(BaseModel):
    """租户配置"""
    tenant = models.OneToOneField(Tenant, on_delete=models.CASCADE, verbose_name='租户')
    config_key = models.CharField('配置键', max_length=100)
    config_value = models.TextField('配置值')
    config_type = models.CharField('配置类型', max_length=20, default='string')
    
    class Meta:
        db_table = 'sys_tenant_config'
        verbose_name = '租户配置'
        verbose_name_plural = '租户配置'
        unique_together = ['tenant', 'config_key']
