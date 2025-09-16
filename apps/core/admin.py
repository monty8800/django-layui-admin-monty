from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe


class BaseAdmin(admin.ModelAdmin):
    """基础Admin类，提供通用的管理界面配置"""
    
    # 通用字段配置
    list_display = ['id', 'created_at', 'updated_at', 'is_active']
    list_filter = ['is_active', 'created_at', 'updated_at']
    search_fields = ['id']
    ordering = ['-created_at']
    
    # 分页配置
    list_per_page = 20
    list_max_show_all = 100
    
    # 只读字段
    readonly_fields = ['id', 'created_at', 'updated_at', 'created_by', 'updated_by']
    
    # 字段集配置
    fieldsets = (
        ('基本信息', {
            'fields': ('is_active', 'remark')
        }),
        ('系统信息', {
            'fields': ('id', 'created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )
    
    def get_list_display(self, request):
        """动态获取列表显示字段"""
        list_display = list(self.list_display)
        
        # 如果模型有name字段，添加到显示列表
        if hasattr(self.model, 'name'):
            if 'name' not in list_display:
                list_display.insert(1, 'name')
        
        # 如果模型有title字段，添加到显示列表
        if hasattr(self.model, 'title'):
            if 'title' not in list_display:
                list_display.insert(1, 'title')
                
        return list_display
    
    def get_search_fields(self, request):
        """动态获取搜索字段"""
        search_fields = list(self.search_fields)
        
        # 添加常见的搜索字段
        if hasattr(self.model, 'name'):
            if 'name' not in search_fields:
                search_fields.append('name')
                
        if hasattr(self.model, 'title'):
            if 'title' not in search_fields:
                search_fields.append('title')
                
        if hasattr(self.model, 'code'):
            if 'code' not in search_fields:
                search_fields.append('code')
                
        return search_fields
    
    def colored_is_active(self, obj):
        """彩色显示激活状态"""
        if obj.is_active:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ 激活</span>'
            )
        else:
            return format_html(
                '<span style="color: red; font-weight: bold;">✗ 禁用</span>'
            )
    colored_is_active.short_description = '状态'
    colored_is_active.admin_order_field = 'is_active'
    
    def short_remark(self, obj):
        """显示简短备注"""
        if obj.remark:
            if len(obj.remark) > 50:
                return obj.remark[:50] + '...'
            return obj.remark
        return '-'
    short_remark.short_description = '备注'
    
    def save_model(self, request, obj, form, change):
        """保存模型时自动设置创建人和更新人"""
        if not change:  # 新建
            obj.created_by = request.user.username
        obj.updated_by = request.user.username
        super().save_model(request, obj, form, change)
    
    def get_actions(self, request):
        """获取批量操作"""
        actions = super().get_actions(request)
        
        # 添加批量激活/禁用操作
        actions['make_active'] = (self.make_active, 'make_active', '批量激活')
        actions['make_inactive'] = (self.make_inactive, 'make_inactive', '批量禁用')
        
        return actions
    
    def make_active(self, request, queryset):
        """批量激活"""
        updated = queryset.update(is_active=True, updated_by=request.user.username)
        self.message_user(request, f'成功激活 {updated} 条记录。')
    make_active.short_description = '激活选中的记录'
    
    def make_inactive(self, request, queryset):
        """批量禁用"""
        updated = queryset.update(is_active=False, updated_by=request.user.username)
        self.message_user(request, f'成功禁用 {updated} 条记录。')
    make_inactive.short_description = '禁用选中的记录'


class TenantAwareAdmin(BaseAdmin):
    """支持多租户的Admin基类"""
    
    def get_queryset(self, request):
        """根据用户租户过滤数据"""
        qs = super().get_queryset(request)
        
        # 如果模型支持多租户且用户有租户信息
        if hasattr(self.model, 'tenant') and hasattr(request.user, 'tenant'):
            if request.user.tenant:
                qs = qs.filter(tenant=request.user.tenant)
        
        return qs
    
    def save_model(self, request, obj, form, change):
        """保存时自动设置租户"""
        if not change and hasattr(obj, 'tenant') and hasattr(request.user, 'tenant'):
            if request.user.tenant and not obj.tenant:
                obj.tenant = request.user.tenant
        
        super().save_model(request, obj, form, change)


class BaseUserAdminMixin:
    """用户Admin混入类，提供BaseAdmin的功能给UserAdmin"""
    
    def colored_is_active(self, obj):
        """彩色显示激活状态"""
        if obj.is_active:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ 激活</span>'
            )
        else:
            return format_html(
                '<span style="color: red; font-weight: bold;">✗ 禁用</span>'
            )
    colored_is_active.short_description = '状态'
    colored_is_active.admin_order_field = 'is_active'
    
    def get_actions(self, request):
        """获取批量操作"""
        actions = super().get_actions(request)
        
        # 添加批量激活/禁用操作
        actions['make_active'] = (self.make_active, 'make_active', '批量激活用户')
        actions['make_inactive'] = (self.make_inactive, 'make_inactive', '批量禁用用户')
        
        return actions
    
    def make_active(self, request, queryset):
        """批量激活用户"""
        updated = queryset.update(is_active=True)
        self.message_user(request, f'成功激活 {updated} 个用户。')
    make_active.short_description = '激活选中的用户'
    
    def make_inactive(self, request, queryset):
        """批量禁用用户"""
        updated = queryset.update(is_active=False)
        self.message_user(request, f'成功禁用 {updated} 个用户。')
    make_inactive.short_description = '禁用选中的用户'
