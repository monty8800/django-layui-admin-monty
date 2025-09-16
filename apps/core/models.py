from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class BaseModel(models.Model):
    """基础模型，包含通用字段"""
    id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    created_by = models.CharField('创建人', max_length=100, blank=True)
    updated_by = models.CharField('更新人', max_length=100, blank=True)
    is_active = models.BooleanField('是否激活', default=True)
    remark = models.TextField('备注', blank=True)

    class Meta:
        abstract = True

    def soft_delete(self):
        """软删除"""
        self.is_active = False
        self.save()


class TenantMixin(models.Model):
    """多租户混入类"""
    tenant = models.ForeignKey(
        'tenant.Tenant',
        on_delete=models.CASCADE,
        verbose_name='租户',
        null=True,
        blank=True
    )

    class Meta:
        abstract = True
