from django.db import models
from django.core.cache import cache
from apps.core.models import BaseModel, TenantMixin


class DictType(BaseModel, TenantMixin):
    """字典类型"""
    name = models.CharField('字典名称', max_length=100)
    code = models.CharField('字典编码', max_length=100)
    description = models.TextField('描述', blank=True)
    is_system = models.BooleanField('系统字典', default=False)
    
    class Meta:
        db_table = 'sys_dict_type'
        verbose_name = '字典类型'
        verbose_name_plural = '字典类型'
        unique_together = ['tenant', 'code']
        ordering = ['code']
        
    def __str__(self):
        return f"{self.name} ({self.code})"
        
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # 清除相关缓存
        cache.delete(f"dict_items_{self.code}")


class DictItem(BaseModel, TenantMixin):
    """字典项"""
    dict_type = models.ForeignKey(DictType, on_delete=models.CASCADE, verbose_name='字典类型')
    label = models.CharField('字典标签', max_length=100)
    value = models.CharField('字典值', max_length=100)
    sort_order = models.IntegerField('排序', default=0)
    css_class = models.CharField('CSS类名', max_length=100, blank=True)
    list_class = models.CharField('列表样式', max_length=100, blank=True)
    is_default = models.BooleanField('默认值', default=False)
    
    class Meta:
        db_table = 'sys_dict_item'
        verbose_name = '字典项'
        verbose_name_plural = '字典项'
        unique_together = ['dict_type', 'value']
        ordering = ['sort_order', 'value']
        
    def __str__(self):
        return f"{self.label} ({self.value})"
        
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # 清除相关缓存
        cache.delete(f"dict_items_{self.dict_type.code}")


class DictCache:
    """字典缓存工具类"""
    
    @staticmethod
    def get_dict_items(dict_code, tenant=None):
        """获取字典项列表"""
        cache_key = f"dict_items_{dict_code}"
        if tenant:
            cache_key += f"_{tenant.id}"
            
        items = cache.get(cache_key)
        if items is None:
            queryset = DictItem.objects.filter(
                dict_type__code=dict_code,
                is_active=True,
                dict_type__is_active=True
            ).select_related('dict_type')
            
            if tenant:
                queryset = queryset.filter(tenant=tenant)
                
            items = list(queryset.values('label', 'value', 'css_class', 'list_class'))
            cache.set(cache_key, items, 3600)  # 缓存1小时
            
        return items
    
    @staticmethod
    def get_dict_label(dict_code, value, tenant=None):
        """根据字典值获取标签"""
        items = DictCache.get_dict_items(dict_code, tenant)
        for item in items:
            if item['value'] == str(value):
                return item['label']
        return value
    
    @staticmethod
    def clear_dict_cache(dict_code=None, tenant=None):
        """清除字典缓存"""
        if dict_code:
            cache_key = f"dict_items_{dict_code}"
            if tenant:
                cache_key += f"_{tenant.id}"
            cache.delete(cache_key)
        else:
            # 清除所有字典缓存（需要实现更精确的缓存管理）
            pass
