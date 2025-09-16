#!/bin/bash

# 生产环境部署脚本

set -e

echo "🚀 开始生产环境部署..."

# 检查环境变量
if [ -z "$DJANGO_SECRET_KEY" ]; then
    echo "❌ 请设置 DJANGO_SECRET_KEY 环境变量"
    exit 1
fi

if [ -z "$DB_PASSWORD" ]; then
    echo "❌ 请设置 DB_PASSWORD 环境变量"
    exit 1
fi

# 激活虚拟环境
if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# 安装依赖
echo "📚 安装生产依赖..."
pip install -r requirements.txt

# 收集静态文件
echo "📦 收集静态文件..."
python manage.py collectstatic --noinput

# 运行数据库迁移
echo "🗄️ 运行数据库迁移..."
python manage.py migrate

# 创建超级用户（如果不存在）
echo "👤 检查超级用户..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(is_superuser=True).exists():
    print('请手动创建超级用户: python manage.py createsuperuser')
"

# 检查配置
echo "🔍 检查配置..."
python manage.py check --deploy

echo "✅ 部署完成！"
echo ""
echo "📋 生产环境启动命令："
echo "gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4"
