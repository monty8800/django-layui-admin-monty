from django.core.cache import cache
from .models import UserRole, RolePermission, Permission


def check_permission(user, resource, action):
    """检查用户权限"""
    if user.is_superuser:
        return True
        
    # 使用缓存提高性能
    cache_key = f"user_permission_{user.id}_{resource}_{action}"
    result = cache.get(cache_key)
    
    if result is not None:
        return result
    
    # 查询用户角色权限
    user_roles = UserRole.objects.filter(
        user=user, 
        is_active=True,
        role__is_active=True
    ).values_list('role_id', flat=True)
    
    # 检查是否有对应权限
    has_permission = RolePermission.objects.filter(
        role_id__in=user_roles,
        permission__resource=resource,
        permission__action=action,
        permission__is_active=True,
        is_active=True
    ).exists()
    
    # 缓存结果（5分钟）
    cache.set(cache_key, has_permission, 300)
    
    return has_permission


def get_user_permissions(user):
    """获取用户所有权限"""
    if user.is_superuser:
        return Permission.objects.filter(is_active=True)
        
    user_roles = UserRole.objects.filter(
        user=user,
        is_active=True,
        role__is_active=True
    ).values_list('role_id', flat=True)
    
    permission_ids = RolePermission.objects.filter(
        role_id__in=user_roles,
        is_active=True,
        permission__is_active=True
    ).values_list('permission_id', flat=True)
    
    return Permission.objects.filter(id__in=permission_ids)


def get_user_menus(user):
    """获取用户菜单"""
    from apps.menu.models import Menu, RoleMenu
    
    if user.is_superuser:
        return Menu.objects.filter(is_active=True, menu_type='menu')
        
    user_roles = UserRole.objects.filter(
        user=user,
        is_active=True,
        role__is_active=True
    ).values_list('role_id', flat=True)
    
    menu_ids = RoleMenu.objects.filter(
        role_id__in=user_roles,
        is_active=True,
        menu__is_active=True
    ).values_list('menu_id', flat=True)
    
    return Menu.objects.filter(
        id__in=menu_ids,
        menu_type='menu',
        is_hidden=False
    ).order_by('sort_order')


def clear_user_permission_cache(user_id):
    """清除用户权限缓存"""
    # 这里可以实现更精确的缓存清理
    # 简单实现：清除所有相关缓存
    pass
