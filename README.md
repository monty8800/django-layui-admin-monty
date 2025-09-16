# Django + Layui 企业级管理后台脚手架

基于 Django 5.1 + Layui 2.11.6 的企业级后台管理系统脚手架，提供完整的 RBAC 权限管理、多租户支持、代码生成器等功能。

## ✨ 功能特性

### 🔐 权限管理
- **RBAC 权限控制**：基于角色的访问控制，支持细粒度权限管理
- **多租户支持**：完整的 SaaS 多租户架构
- **数据权限**：支持全部、部门、个人等数据范围控制
- **菜单管理**：动态菜单配置，支持按钮级权限控制

### 👥 用户管理
- **用户管理**：用户增删改查、部门管理、角色分配
- **登录安全**：登录日志、IP 限制、密码策略
- **用户配置**：个人设置、主题切换、多语言支持

### 📊 系统监控
- **操作日志**：详细的用户操作记录和审计
- **登录日志**：登录历史、异常登录检测
- **系统日志**：应用错误日志、性能监控

### 📁 文件管理
- **文件上传**：支持多种文件类型上传
- **文件分类**：灵活的文件分类管理
- **下载统计**：文件下载次数统计

### 📚 数据字典
- **字典管理**：系统配置项统一管理
- **缓存优化**：字典数据缓存提升性能
- **动态配置**：支持运行时配置修改

### 🛠️ 代码生成
- **CRUD 生成**：自动生成增删改查代码
- **模板定制**：支持自定义代码模板
- **批量生成**：支持批量表结构导入生成

### 🔌 API 接口
- **REST API**：基于 Django REST Framework
- **接口文档**：自动生成 API 文档
- **权限控制**：API 级别的权限验证

## 🚀 快速开始

### 环境要求

- Python 3.8+
- uv (推荐) 或 pip
- PostgreSQL 12+ (可选，默认使用 SQLite)
- Redis 6+ (可选)

### 一键启动

```bash
# 克隆项目
git clone <repository-url>
cd django-layui-admin-monty

# 运行初始化脚本
chmod +x scripts/init_dev.sh
./scripts/init_dev.sh
```

### 手动安装

1. **创建虚拟环境**
```bash
# 使用 uv (推荐)
uv venv
source .venv/bin/activate

# 或使用 pip
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
```

2. **安装依赖**
```bash
# 使用 uv (推荐)
uv pip install -r requirements.txt

# 或使用 pip
pip install -r requirements.txt
```

3. **配置环境变量**
```bash
cp .env.example .env
# 编辑 .env 文件配置数据库等信息
```

4. **数据库迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **初始化数据**
```bash
python manage.py init_data
```

6. **创建超级用户**
```bash
python manage.py createsuperuser
```

7. **启动服务**
```bash
python manage.py runserver
```

访问 http://127.0.0.1:8000 查看应用。

### 默认账号

系统初始化后会创建以下测试账号：

| 用户名 | 密码 | 角色 | 部门 |
|--------|------|------|------|
| admin | admin123456 | 超级管理员 | - |
| tech_manager | 123456 | 超级管理员 | 技术部 |
| product_manager | 123456 | 普通用户 | 产品部 |
| developer | 123456 | 普通用户 | 技术部 |

## 🐳 Docker 部署

### 开发环境

```bash
# 启动开发环境
chmod +x scripts/docker_dev.sh
./scripts/docker_dev.sh
```

### 生产环境

```bash
# 构建并启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f web
```

服务包括：
- **web**: Django 应用
- **db**: PostgreSQL 数据库
- **redis**: Redis 缓存
- **celery**: Celery 工作进程
- **celery-beat**: Celery 定时任务

## 📁 项目结构

```
django-layui-admin-monty/
├── apps/                      # 应用模块
│   ├── accounts/             # 用户管理
│   │   ├── models.py        # 用户、部门、用户配置模型
│   │   ├── views.py         # 登录、登出视图
│   │   └── admin.py         # Django Admin 配置
│   ├── api/                 # REST API 接口
│   │   ├── serializers.py   # 序列化器
│   │   ├── views.py         # API 视图
│   │   └── urls.py          # API 路由
│   ├── core/                # 核心模块
│   │   └── models.py        # 基础模型、多租户混入
│   ├── rbac/                # 权限管理
│   │   ├── models.py        # 权限、角色、用户角色模型
│   │   ├── middleware.py    # 权限中间件
│   │   └── utils.py         # 权限工具函数
│   ├── tenant/              # 多租户
│   │   ├── models.py        # 租户、域名模型
│   │   └── middleware.py    # 租户中间件
│   ├── menu/                # 菜单管理
│   ├── logging/             # 日志管理
│   ├── filemanager/         # 文件管理
│   ├── dictionary/          # 数据字典
│   ├── generator/           # 代码生成器
│   └── system/              # 系统管理
│       ├── views.py         # Dashboard 和管理视图
│       ├── urls.py          # 系统路由
│       └── management/      # 管理命令
├── config/                   # 项目配置
│   ├── settings.py          # Django 设置
│   ├── urls.py              # 主路由配置
│   └── wsgi.py              # WSGI 配置
├── templates/               # 模板文件
│   ├── base.html            # 基础模板
│   ├── dashboard.html       # 仪表盘模板
│   ├── login.html           # 登录页面
│   └── system/              # 系统管理模板
│       ├── users/           # 用户管理模板
│       ├── roles/           # 角色管理模板
│       ├── files/           # 文件管理模板
│       └── logs/            # 日志管理模板
├── static/                  # 静态文件
│   ├── css/custom.css       # 自定义样式
│   └── js/main.js           # 主要 JavaScript
├── scripts/                 # 部署脚本
│   ├── init_dev.sh          # 开发环境初始化
│   ├── docker_dev.sh        # Docker 开发环境
│   └── deploy.sh            # 生产环境部署
├── docker-compose.yml       # Docker Compose 配置
├── Dockerfile              # Docker 镜像配置
├── requirements.txt        # Python 依赖
└── .env.example           # 环境变量示例
```

## 🎨 界面预览

### Dashboard 仪表盘
- 📊 统计卡片：用户总数、角色数量、文件数量、今日登录
- 📈 登录趋势图表：ECharts 可视化图表
- 📢 系统通知面板
- 📋 最近操作记录

### 用户管理
- 👥 用户列表：支持搜索、筛选、分页
- ✏️ 用户编辑：完整的用户信息管理
- 🔄 批量操作：批量删除、导出
- 🔐 密码重置：一键重置用户密码

### 角色管理
- 🎭 角色列表：角色信息管理
- ⚙️ 权限设置：可视化权限分配
- 🏷️ 角色分类：系统角色、自定义角色

### 文件管理
- 📁 文件列表：文件信息展示
- ⬆️ 文件上传：支持多文件上传
- 👁️ 文件预览：图片预览、文档预览
- 📊 下载统计：文件下载记录

### 日志管理
- 📝 操作日志：详细的用户操作记录
- 🔑 登录日志：用户登录历史
- 🖥️ 系统日志：系统运行日志

## 🔌 API 接口

### 认证接口
- `POST /accounts/login/` - 用户登录
- `POST /accounts/logout/` - 用户登出

### 用户管理 API
- `GET /api/users/` - 获取用户列表
- `POST /api/users/` - 创建用户
- `GET /api/users/{id}/` - 获取用户详情
- `PUT /api/users/{id}/` - 更新用户
- `DELETE /api/users/{id}/` - 删除用户
- `POST /api/users/{id}/reset-password/` - 重置密码
- `POST /api/users/batch-delete/` - 批量删除

### 角色管理 API
- `GET /api/roles/` - 获取角色列表
- `POST /api/roles/` - 创建角色
- `GET /api/roles/{id}/` - 获取角色详情
- `PUT /api/roles/{id}/` - 更新角色
- `DELETE /api/roles/{id}/` - 删除角色

### 文件管理 API
- `GET /api/files/` - 获取文件列表
- `POST /api/files/upload/` - 上传文件
- `GET /api/files/{id}/download/` - 下载文件
- `DELETE /api/files/{id}/` - 删除文件

### 日志管理 API
- `GET /api/operation-logs/` - 获取操作日志
- `GET /api/login-logs/` - 获取登录日志
- `POST /api/operation-logs/clear/` - 清空操作日志

### Dashboard API
- `GET /api/dashboard/stats/` - 获取统计数据
- `GET /api/dashboard/login-trend/` - 获取登录趋势

## 🔧 开发指南

### 添加新功能模块

1. **创建应用**
```bash
python manage.py startapp your_app
```

2. **注册应用**
在 `config/settings.py` 中添加应用到 `INSTALLED_APPS`

3. **创建模型**
继承 `BaseModel` 和 `TenantMixin`：
```python
from apps.core.models import BaseModel, TenantMixin

class YourModel(BaseModel, TenantMixin):
    name = models.CharField('名称', max_length=100)
    # 其他字段...
```

4. **创建 API**
在 `apps/api/` 中添加序列化器和视图

5. **创建前端页面**
在 `templates/system/` 中添加页面模板

### 自定义权限

```python
# 在视图中检查权限
from apps.rbac.utils import check_permission

@login_required
def your_view(request):
    if not check_permission(request.user, 'your_resource', 'your_action'):
        return HttpResponseForbidden('权限不足')
    # 业务逻辑...
```

### 添加菜单

在数据库中添加菜单记录，或通过管理命令：
```python
# apps/system/management/commands/init_data.py
Menu.objects.create(
    name='your_menu',
    title='你的菜单',
    path='/your/path',
    icon='layui-icon-your-icon',
    sort_order=10
)
```
   - 在模板中使用 `{% if perms.app.permission %}` 控制显示

## 🚀 部署指南

### 生产环境部署

```bash
# 设置环境变量
export DJANGO_SECRET_KEY="your-secret-key"
export DJANGO_DEBUG=False
export DB_PASSWORD="your-db-password"

# 运行部署脚本
./scripts/deploy.sh

# 启动服务（使用 Gunicorn）
gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

### Docker 生产部署

```bash
# 构建生产镜像
docker-compose -f docker-compose.prod.yml build

# 启动生产服务
docker-compose -f docker-compose.prod.yml up -d
```

## 🤝 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🆘 支持

如果你在使用过程中遇到问题，可以通过以下方式获取帮助：

- 提交 [Issue](https://github.com/your-repo/issues)
- 查看 [Wiki 文档](https://github.com/your-repo/wiki)
- 发送邮件至：support@example.com

## 🎯 路线图

- [ ] 前后端分离版本
- [ ] 微服务架构支持
- [ ] 移动端适配
- [ ] 更多第三方集成
- [ ] 插件系统
- [ ] 国际化支持

---

⭐ 如果这个项目对你有帮助，请给个 Star 支持一下！
