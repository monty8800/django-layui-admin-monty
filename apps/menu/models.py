from django.db import models
from apps.core.models import BaseModel, TenantMixin


class Menu(BaseModel, TenantMixin):
    """菜单模型"""
    MENU_TYPES = [
        ('menu', '菜单'),
        ('button', '按钮'),
        ('api', 'API'),
    ]
    
    name = models.CharField('菜单名称', max_length=100)
    title = models.CharField('菜单标题', max_length=100)
    icon = models.CharField('图标', max_length=100, blank=True)
    path = models.CharField('路径', max_length=200, blank=True)
    component = models.CharField('组件', max_length=200, blank=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name='父菜单'
    )
    menu_type = models.CharField('菜单类型', max_length=10, choices=MENU_TYPES, default='menu')
    permission_code = models.CharField('权限编码', max_length=100, blank=True)
    sort_order = models.IntegerField('排序', default=0)
    is_hidden = models.BooleanField('隐藏', default=False)
    is_cache = models.BooleanField('缓存', default=True)
    is_affix = models.BooleanField('固定标签', default=False)
    redirect = models.CharField('重定向', max_length=200, blank=True)
    
    class Meta:
        db_table = 'sys_menu'
        verbose_name = '菜单'
        verbose_name_plural = '菜单管理'
        ordering = ['sort_order', 'name']
        
    def __str__(self):
        return self.title
        
    @property
    def level(self):
        """获取菜单层级"""
        if not self.parent:
            return 1
        return self.parent.level + 1
        
    def get_children(self):
        """获取子菜单"""
        return Menu.objects.filter(parent=self, is_active=True).order_by('sort_order')


class RoleMenu(BaseModel):
    """角色菜单关联"""
    role = models.ForeignKey(
        'rbac.Role',
        on_delete=models.CASCADE,
        verbose_name='角色'
    )
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, verbose_name='菜单')
    
    class Meta:
        db_table = 'sys_role_menu'
        verbose_name = '角色菜单'
        verbose_name_plural = '角色菜单'
        unique_together = ['role', 'menu']
