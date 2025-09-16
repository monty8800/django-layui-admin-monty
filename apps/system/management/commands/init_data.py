from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from apps.accounts.models import Department
from apps.rbac.models import Role, Permission, UserRole, RolePermission
from apps.menu.models import Menu, RoleMenu
from apps.dictionary.models import DictType, DictItem
from apps.tenant.models import Tenant, Domain
from apps.logging.models import LoginLog, OperationLog

User = get_user_model()


class Command(BaseCommand):
    help = '初始化系统基础数据'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('开始初始化系统数据...'))
        
        with transaction.atomic():
            # 创建默认租户
            self.create_default_tenant()
            
            # 创建部门
            self.create_departments()
            
            # 创建权限
            self.create_permissions()
            
            # 创建角色
            self.create_roles()
            
            # 创建菜单
            self.create_menus()
            
            # 创建数据字典
            self.create_dictionaries()
            
            # 创建测试用户
            self.create_test_users()
            
            # 创建测试日志
            self.create_test_logs()
        
        self.stdout.write(self.style.SUCCESS('系统数据初始化完成！'))

    def create_default_tenant(self):
        """创建默认租户"""
        tenant, created = Tenant.objects.get_or_create(
            code='default',
            defaults={
                'name': '默认租户',
                'contact_name': '系统管理员',
                'contact_email': 'admin@example.com',
                'max_users': 1000,
                'is_active': True
            }
        )
        
        if created:
            # 创建默认域名
            Domain.objects.get_or_create(
                domain='localhost',
                defaults={
                    'tenant': tenant,
                    'is_primary': True,
                    'is_active': True
                }
            )
            self.stdout.write('创建默认租户: ' + tenant.name)

    def create_departments(self):
        """创建部门"""
        departments_data = [
            {'name': '总经理办公室', 'code': 'CEO', 'sort_order': 1},
            {'name': '技术部', 'code': 'TECH', 'sort_order': 2},
            {'name': '产品部', 'code': 'PRODUCT', 'sort_order': 3},
            {'name': '运营部', 'code': 'OPERATION', 'sort_order': 4},
            {'name': '人事部', 'code': 'HR', 'sort_order': 5},
            {'name': '财务部', 'code': 'FINANCE', 'sort_order': 6},
        ]
        
        for dept_data in departments_data:
            dept, created = Department.objects.get_or_create(
                code=dept_data['code'],
                defaults=dept_data
            )
            if created:
                self.stdout.write(f'创建部门: {dept.name}')

    def create_permissions(self):
        """创建权限"""
        permissions_data = [
            # 用户管理权限
            {'name': '查看用户', 'code': 'user:view', 'resource': 'user', 'action': 'view'},
            {'name': '新增用户', 'code': 'user:create', 'resource': 'user', 'action': 'create'},
            {'name': '编辑用户', 'code': 'user:update', 'resource': 'user', 'action': 'update'},
            {'name': '删除用户', 'code': 'user:delete', 'resource': 'user', 'action': 'delete'},
            
            # 角色管理权限
            {'name': '查看角色', 'code': 'role:view', 'resource': 'role', 'action': 'view'},
            {'name': '新增角色', 'code': 'role:create', 'resource': 'role', 'action': 'create'},
            {'name': '编辑角色', 'code': 'role:update', 'resource': 'role', 'action': 'update'},
            {'name': '删除角色', 'code': 'role:delete', 'resource': 'role', 'action': 'delete'},
            
            # 权限管理权限
            {'name': '查看权限', 'code': 'permission:view', 'resource': 'permission', 'action': 'view'},
            {'name': '分配权限', 'code': 'permission:assign', 'resource': 'permission', 'action': 'assign'},
            
            # 部门管理权限
            {'name': '查看部门', 'code': 'department:view', 'resource': 'department', 'action': 'view'},
            {'name': '新增部门', 'code': 'department:create', 'resource': 'department', 'action': 'create'},
            {'name': '编辑部门', 'code': 'department:update', 'resource': 'department', 'action': 'update'},
            {'name': '删除部门', 'code': 'department:delete', 'resource': 'department', 'action': 'delete'},
            
            # 文件管理权限
            {'name': '查看文件', 'code': 'file:view', 'resource': 'file', 'action': 'view'},
            {'name': '上传文件', 'code': 'file:upload', 'resource': 'file', 'action': 'upload'},
            {'name': '下载文件', 'code': 'file:download', 'resource': 'file', 'action': 'download'},
            {'name': '删除文件', 'code': 'file:delete', 'resource': 'file', 'action': 'delete'},
            
            # 日志管理权限
            {'name': '查看操作日志', 'code': 'log:operation:view', 'resource': 'operation_log', 'action': 'view'},
            {'name': '查看登录日志', 'code': 'log:login:view', 'resource': 'login_log', 'action': 'view'},
            {'name': '清空日志', 'code': 'log:clear', 'resource': 'log', 'action': 'clear'},
            
            # 系统设置权限
            {'name': '系统配置', 'code': 'system:config', 'resource': 'system', 'action': 'config'},
            {'name': '数据字典', 'code': 'dict:manage', 'resource': 'dictionary', 'action': 'manage'},
        ]
        
        for perm_data in permissions_data:
            perm, created = Permission.objects.get_or_create(
                code=perm_data['code'],
                defaults=perm_data
            )
            if created:
                self.stdout.write(f'创建权限: {perm.name}')

    def create_roles(self):
        """创建角色"""
        # 创建超级管理员角色
        admin_role, created = Role.objects.get_or_create(
            code='admin',
            defaults={
                'name': '超级管理员',
                'description': '拥有系统所有权限',
                'is_system': True,
                'is_active': True
            }
        )
        
        if created:
            # 给超级管理员分配所有权限
            permissions = Permission.objects.all()
            for perm in permissions:
                RolePermission.objects.get_or_create(
                    role=admin_role,
                    permission=perm
                )
            self.stdout.write('创建角色: ' + admin_role.name)
        
        # 创建普通用户角色
        user_role, created = Role.objects.get_or_create(
            code='user',
            defaults={
                'name': '普通用户',
                'description': '普通用户权限',
                'is_system': True,
                'is_active': True
            }
        )
        
        if created:
            # 给普通用户分配基础权限
            basic_permissions = Permission.objects.filter(
                code__in=['user:view', 'file:view', 'file:upload', 'file:download']
            )
            for perm in basic_permissions:
                RolePermission.objects.get_or_create(
                    role=user_role,
                    permission=perm
                )
            self.stdout.write('创建角色: ' + user_role.name)

    def create_menus(self):
        """创建菜单"""
        menus_data = [
            {
                'name': 'dashboard',
                'title': '仪表盘',
                'path': '/',
                'icon': 'layui-icon-home',
                'sort_order': 1,
                'menu_type': 'menu'
            },
            {
                'name': 'user_management',
                'title': '用户管理',
                'path': '/system/users',
                'icon': 'layui-icon-user',
                'sort_order': 2,
                'menu_type': 'catalog'
            },
            {
                'name': 'rbac_management',
                'title': '权限管理',
                'path': '/system/rbac',
                'icon': 'layui-icon-vercode',
                'sort_order': 3,
                'menu_type': 'catalog'
            },
            {
                'name': 'file_management',
                'title': '文件管理',
                'path': '/system/files',
                'icon': 'layui-icon-file',
                'sort_order': 4,
                'menu_type': 'catalog'
            },
            {
                'name': 'log_management',
                'title': '日志管理',
                'path': '/system/logs',
                'icon': 'layui-icon-log',
                'sort_order': 5,
                'menu_type': 'catalog'
            },
            {
                'name': 'system_settings',
                'title': '系统设置',
                'path': '/system/settings',
                'icon': 'layui-icon-set',
                'sort_order': 6,
                'menu_type': 'catalog'
            },
        ]
        
        for menu_data in menus_data:
            menu, created = Menu.objects.get_or_create(
                name=menu_data['name'],
                defaults=menu_data
            )
            if created:
                self.stdout.write(f'创建菜单: {menu.title}')

    def create_dictionaries(self):
        """创建数据字典"""
        dict_types_data = [
            {
                'name': '用户状态',
                'code': 'user_status',
                'description': '用户账号状态',
                'is_system': True
            },
            {
                'name': '文件类型',
                'code': 'file_type',
                'description': '文件分类类型',
                'is_system': True
            },
            {
                'name': '日志类型',
                'code': 'log_type',
                'description': '操作日志类型',
                'is_system': True
            },
        ]
        
        for dict_type_data in dict_types_data:
            dict_type, created = DictType.objects.get_or_create(
                code=dict_type_data['code'],
                defaults=dict_type_data
            )
            
            if created:
                self.stdout.write(f'创建字典类型: {dict_type.name}')
                
                # 创建字典项
                if dict_type.code == 'user_status':
                    items = [
                        {'label': '正常', 'value': '1', 'sort_order': 1, 'is_default': True},
                        {'label': '禁用', 'value': '0', 'sort_order': 2},
                    ]
                elif dict_type.code == 'file_type':
                    items = [
                        {'label': '图片', 'value': 'image', 'sort_order': 1},
                        {'label': '文档', 'value': 'document', 'sort_order': 2},
                        {'label': '视频', 'value': 'video', 'sort_order': 3},
                        {'label': '音频', 'value': 'audio', 'sort_order': 4},
                        {'label': '其他', 'value': 'other', 'sort_order': 5},
                    ]
                elif dict_type.code == 'log_type':
                    items = [
                        {'label': '新增', 'value': 'CREATE', 'sort_order': 1},
                        {'label': '修改', 'value': 'UPDATE', 'sort_order': 2},
                        {'label': '删除', 'value': 'DELETE', 'sort_order': 3},
                        {'label': '登录', 'value': 'LOGIN', 'sort_order': 4},
                        {'label': '登出', 'value': 'LOGOUT', 'sort_order': 5},
                    ]
                else:
                    items = []
                
                for item_data in items:
                    item_data['dict_type'] = dict_type
                    DictItem.objects.get_or_create(
                        dict_type=dict_type,
                        value=item_data['value'],
                        defaults=item_data
                    )

    def create_test_users(self):
        """创建测试用户"""
        tech_dept = Department.objects.get(code='TECH')
        product_dept = Department.objects.get(code='PRODUCT')
        admin_role = Role.objects.get(code='admin')
        user_role = Role.objects.get(code='user')
        
        test_users = [
            {
                'username': 'tech_manager',
                'first_name': '张',
                'last_name': '技术',
                'email': 'tech@example.com',
                'department': tech_dept,
                'position': '技术经理',
                'employee_id': 'EMP001',
                'role': admin_role
            },
            {
                'username': 'product_manager',
                'first_name': '李',
                'last_name': '产品',
                'email': 'product@example.com',
                'department': product_dept,
                'position': '产品经理',
                'employee_id': 'EMP002',
                'role': user_role
            },
            {
                'username': 'developer',
                'first_name': '王',
                'last_name': '开发',
                'email': 'dev@example.com',
                'department': tech_dept,
                'position': '开发工程师',
                'employee_id': 'EMP003',
                'role': user_role
            },
        ]
        
        for user_data in test_users:
            role = user_data.pop('role')
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={**user_data, 'is_active': True}
            )
            
            if created:
                user.set_password('123456')
                user.save()
                
                # 分配角色
                UserRole.objects.get_or_create(
                    user=user,
                    role=role
                )
                
                self.stdout.write(f'创建测试用户: {user.username}')

    def create_test_logs(self):
        """创建测试日志"""
        users = User.objects.filter(username__in=['tech_manager', 'product_manager', 'developer'])
        
        # 创建登录日志
        for user in users:
            LoginLog.objects.get_or_create(
                username=user.username,
                defaults={
                    'user': user,
                    'login_type': 'WEB',
                    'ip_address': '127.0.0.1',
                    'location': '本地',
                    'user_agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
                    'is_success': True
                }
            )
        
        # 创建操作日志
        for user in users:
            OperationLog.objects.get_or_create(
                user=user,
                defaults={
                    'username': user.username,
                    'log_type': 'LOGIN',
                    'module': '用户管理',
                    'description': f'{user.username} 登录系统',
                    'request_method': 'POST',
                    'request_url': '/accounts/login/',
                    'ip_address': '127.0.0.1',
                    'user_agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
                    'execution_time': 150,
                    'is_success': True
                }
            )
        
        self.stdout.write('创建测试日志数据')
