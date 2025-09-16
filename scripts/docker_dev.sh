#!/bin/bash

# Docker 开发环境启动脚本

set -e

echo "🐳 启动 Docker 开发环境..."

# 检查 Docker 是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker 未安装，请先安装 Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose 未安装，请先安装 Docker Compose"
    exit 1
fi

# 复制环境变量文件
if [ ! -f ".env" ]; then
    echo "📄 创建环境变量文件..."
    cp .env.example .env
fi

# 构建并启动服务
echo "🔨 构建 Docker 镜像..."
docker-compose build

echo "🚀 启动服务..."
docker-compose up -d db redis

# 等待数据库启动
echo "⏳ 等待数据库启动..."
sleep 10

# 启动 Web 服务
echo "🌐 启动 Web 服务..."
docker-compose up -d web

# 启动 Celery 服务
echo "🔄 启动 Celery 服务..."
docker-compose up -d celery celery-beat

echo "✅ Docker 开发环境启动完成！"
echo ""
echo "📋 服务信息："
echo "- Web 应用: http://localhost:8000"
echo "- PostgreSQL: localhost:5432"
echo "- Redis: localhost:6379"
echo ""
echo "🔧 常用命令："
echo "- 查看日志: docker-compose logs -f web"
echo "- 进入容器: docker-compose exec web bash"
echo "- 停止服务: docker-compose down"
echo "- 重启服务: docker-compose restart"
