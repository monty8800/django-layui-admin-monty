#!/usr/bin/env python
"""
初始化自增ID数据脚本
"""
import os
import sys
import django

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.hashers import make_password
from apps.accounts.models import User, Department
from apps.rbac.models import Role, Permission, UserRole
from apps.tenant.models import Tenant
from apps.dictionary.models import DictType, DictItem


def create_initial_data():
    """创建初始数据"""
    print("🚀 开始创建自增ID测试数据...")
    
    # 1. 创建租户
    tenant, created = Tenant.objects.get_or_create(
        code='default',
        defaults={
            'name': '默认租户',
            'domain': 'localhost',
            'is_active': True
        }
    )
    if created:
        print(f"✅ 创建租户: {tenant.name} (ID: {tenant.id})")
    
    # 2. 创建角色
    roles_data = [
        {'name': '超级管理员', 'code': 'super_admin', 'description': '系统超级管理员，拥有所有权限'},
        {'name': '管理员', 'code': 'admin', 'description': '系统管理员'},
        {'name': '普通用户', 'code': 'user', 'description': '普通用户'},
    ]
    
    roles = {}
    for role_data in roles_data:
        role, created = Role.objects.get_or_create(
            code=role_data['code'],
            defaults={
                'name': role_data['name'],
                'description': role_data['description'],
                'tenant': tenant,
                'is_active': True
            }
        )
        roles[role_data['code']] = role
        if created:
            print(f"✅ 创建角色: {role.name} (ID: {role.id})")
    
    # 3. 创建部门
    departments_data = [
        {'name': '技术部', 'code': 'TECH'},
        {'name': '产品部', 'code': 'PRODUCT'},
        {'name': '运营部', 'code': 'OPERATION'},
        {'name': '人事部', 'code': 'HR'},
    ]
    
    departments = {}
    for dept_data in departments_data:
        dept, created = Department.objects.get_or_create(
            code=dept_data['code'],
            defaults={
                'name': dept_data['name'],
                'tenant': tenant,
                'is_active': True,
                'sort_order': 1
            }
        )
        departments[dept_data['code']] = dept
        if created:
            print(f"✅ 创建部门: {dept.name} (ID: {dept.id})")
    
    # 4. 创建用户
    users_data = [
        {
            'username': 'admin',
            'first_name': '系统管理员',
            'email': 'admin@example.com',
            'phone': '13800138000',
            'department': 'TECH',
            'role': 'super_admin',
            'position': '系统管理员',
            'is_superuser': True
        },
        {
            'username': 'tech_manager',
            'first_name': '技术经理',
            'email': 'tech@example.com',
            'phone': '13800138001',
            'department': 'TECH',
            'role': 'admin',
            'position': '技术经理'
        },
        {
            'username': 'product_manager',
            'first_name': '产品经理',
            'email': 'product@example.com',
            'phone': '13800138002',
            'department': 'PRODUCT',
            'role': 'user',
            'position': '产品经理'
        },
        {
            'username': 'developer',
            'first_name': '开发工程师',
            'email': 'dev@example.com',
            'phone': '13800138003',
            'department': 'TECH',
            'role': 'user',
            'position': '开发工程师'
        },
    ]
    
    for user_data in users_data:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'first_name': user_data['first_name'],
                'email': user_data['email'],
                'phone': user_data['phone'],
                'department': departments[user_data['department']],
                'position': user_data['position'],
                'tenant': tenant,
                'is_active': True,
                'is_staff': True,
                'is_superuser': user_data.get('is_superuser', False),
                'password': make_password('123456')
            }
        )
        
        if created:
            # 分配角色
            UserRole.objects.create(
                user=user,
                role=roles[user_data['role']]
            )
            print(f"✅ 创建用户: {user.first_name} ({user.username}) (ID: {user.id})")
    
    # 5. 创建数据字典
    dict_types_data = [
        {'code': 'gender', 'name': '性别', 'description': '用户性别选项'},
        {'code': 'status', 'name': '状态', 'description': '通用状态选项'},
    ]
    
    for dict_type_data in dict_types_data:
        dict_type, created = DictType.objects.get_or_create(
            code=dict_type_data['code'],
            defaults={
                'name': dict_type_data['name'],
                'description': dict_type_data['description'],
                'tenant': tenant,
                'is_active': True
            }
        )
        if created:
            print(f"✅ 创建字典类型: {dict_type.name} (ID: {dict_type.id})")
            
            # 创建字典项
            if dict_type_data['code'] == 'gender':
                items = [
                    {'label': '男', 'value': 'male', 'sort_order': 1},
                    {'label': '女', 'value': 'female', 'sort_order': 2},
                ]
            elif dict_type_data['code'] == 'status':
                items = [
                    {'label': '启用', 'value': 'active', 'sort_order': 1},
                    {'label': '禁用', 'value': 'inactive', 'sort_order': 2},
                ]
            
            for item_data in items:
                DictItem.objects.create(
                    dict_type=dict_type,
                    label=item_data['label'],
                    value=item_data['value'],
                    sort_order=item_data['sort_order'],
                    tenant=tenant,
                    is_active=True
                )
    
    print("\n🎉 自增ID测试数据创建完成！")
    print("\n📊 数据统计:")
    print(f"- 租户: {Tenant.objects.count()} 个")
    print(f"- 角色: {Role.objects.count()} 个")
    print(f"- 部门: {Department.objects.count()} 个")
    print(f"- 用户: {User.objects.count()} 个")
    print(f"- 字典类型: {DictType.objects.count()} 个")
    print(f"- 字典项: {DictItem.objects.count()} 个")
    
    print("\n🔑 测试账号:")
    print("用户名: admin, 密码: 123456 (超级管理员)")
    print("用户名: tech_manager, 密码: 123456")
    print("用户名: product_manager, 密码: 123456")
    print("用户名: developer, 密码: 123456")
    
    # 显示一些自增ID示例
    print("\n🆔 自增ID示例:")
    for user in User.objects.all()[:3]:
        print(f"- 用户 {user.first_name}: {user.id}")
    for dept in Department.objects.all()[:3]:
        print(f"- 部门 {dept.name}: {dept.id}")


if __name__ == '__main__':
    create_initial_data()
