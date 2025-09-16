from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'departments', views.DepartmentViewSet)
router.register(r'roles', views.RoleViewSet)
router.register(r'permissions', views.PermissionViewSet)
router.register(r'files', views.FileInfoViewSet)
router.register(r'file-categories', views.FileCategoryViewSet)
router.register(r'operation-logs', views.OperationLogViewSet)
router.register(r'login-logs', views.LoginLogViewSet)
router.register(r'system-logs', views.SystemLogViewSet)
router.register(r'dict-types', views.DictTypeViewSet)
router.register(r'dict-items', views.DictItemViewSet)
router.register(r'tenants', views.TenantViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
