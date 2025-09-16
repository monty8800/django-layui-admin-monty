#!/bin/bash

# Django + Layui 管理后台开发环境初始化脚本

set -e

echo "🚀 开始初始化 Django + Layui 管理后台开发环境..."

# 检查 Python 版本
python_version=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
required_version="3.11"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 版本需要 >= 3.11，当前版本: $python_version"
    exit 1
fi

echo "✅ Python 版本检查通过: $python_version"

# 创建虚拟环境
if [ ! -d ".venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv .venv
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source .venv/bin/activate

# 升级 pip
echo "⬆️ 升级 pip..."
pip install --upgrade pip

# 安装依赖
echo "📚 安装 Python 依赖..."
pip install -r requirements.txt

# 复制环境变量文件
if [ ! -f ".env" ]; then
    echo "📄 创建环境变量文件..."
    cp .env.example .env
    echo "⚠️  请编辑 .env 文件配置数据库等信息"
fi

# 创建必要目录
echo "📁 创建必要目录..."
mkdir -p logs media staticfiles

# 检查 PostgreSQL 连接
echo "🔍 检查数据库连接..."
if command -v docker &> /dev/null && docker ps | grep -q postgres; then
    echo "✅ 检测到 Docker PostgreSQL 容器正在运行"
elif command -v psql &> /dev/null; then
    echo "✅ 检测到本地 PostgreSQL"
else
    echo "⚠️  未检测到 PostgreSQL，请确保数据库已启动"
fi

# 运行数据库迁移
echo "🗄️ 运行数据库迁移..."
python manage.py makemigrations
python manage.py migrate

# 创建超级用户
echo "👤 创建超级用户..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123456')
    print('超级用户已创建: admin/admin123456')
else:
    print('超级用户已存在')
"

# 收集静态文件
echo "📦 收集静态文件..."
python manage.py collectstatic --noinput

# 初始化基础数据
echo "🌱 初始化基础数据..."
python manage.py shell -c "
from apps.tenant.models import Tenant, Domain
from apps.rbac.models import Role, Permission
from apps.dictionary.models import DictType, DictItem

# 创建默认租户
if not Tenant.objects.exists():
    tenant = Tenant.objects.create(
        name='默认租户',
        code='default',
        domain='localhost'
    )
    Domain.objects.create(
        tenant=tenant,
        domain='localhost',
        is_primary=True
    )
    print('默认租户已创建')

# 创建基础角色
if not Role.objects.exists():
    Role.objects.create(
        name='超级管理员',
        code='super_admin',
        description='系统超级管理员',
        is_system=True
    )
    Role.objects.create(
        name='管理员',
        code='admin',
        description='系统管理员'
    )
    print('基础角色已创建')

# 创建基础字典
if not DictType.objects.exists():
    # 用户状态
    user_status = DictType.objects.create(
        name='用户状态',
        code='user_status',
        description='用户账号状态'
    )
    DictItem.objects.bulk_create([
        DictItem(dict_type=user_status, label='正常', value='1', sort_order=1),
        DictItem(dict_type=user_status, label='停用', value='0', sort_order=2),
    ])
    
    # 性别
    gender = DictType.objects.create(
        name='性别',
        code='gender',
        description='用户性别'
    )
    DictItem.objects.bulk_create([
        DictItem(dict_type=gender, label='男', value='1', sort_order=1),
        DictItem(dict_type=gender, label='女', value='2', sort_order=2),
        DictItem(dict_type=gender, label='未知', value='0', sort_order=3),
    ])
    
    print('基础字典已创建')
"

echo "🎉 开发环境初始化完成！"
echo ""
echo "📋 接下来的步骤："
echo "1. 编辑 .env 文件配置数据库连接"
echo "2. 运行 python manage.py runserver 启动开发服务器"
echo "3. 访问 http://127.0.0.1:8000/ 查看应用"
echo "4. 访问 http://127.0.0.1:8000/admin/ 查看管理后台"
echo ""
echo "🔑 默认管理员账号: admin/admin123456"
