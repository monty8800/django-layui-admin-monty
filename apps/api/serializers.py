from rest_framework import serializers
from django.contrib.auth import get_user_model
from apps.accounts.models import Department, UserProfile
from apps.rbac.models import Role, Permission, UserRole
from apps.filemanager.models import FileInfo, FileCategory
from apps.logging.models import OperationLog, LoginLog, SystemLog
from apps.dictionary.models import DictType, DictItem
from apps.tenant.models import Tenant, Domain

User = get_user_model()


class DepartmentSerializer(serializers.ModelSerializer):
    """部门序列化器"""
    parent_name = serializers.CharField(source='parent.name', read_only=True)
    manager_name = serializers.CharField(source='manager.username', read_only=True)
    
    class Meta:
        model = Department
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    """用户序列化器"""
    department_name = serializers.CharField(source='department.name', read_only=True)
    password = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'phone', 
                 'avatar', 'department', 'department_name', 'position', 'employee_id',
                 'is_active', 'is_staff', 'last_login', 'date_joined', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    
    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User.objects.create_user(**validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user
    
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class RoleSerializer(serializers.ModelSerializer):
    """角色序列化器"""
    permission_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Role
        fields = '__all__'
    
    def get_permission_count(self, obj):
        return obj.permissions.count()


class PermissionSerializer(serializers.ModelSerializer):
    """权限序列化器"""
    
    class Meta:
        model = Permission
        fields = '__all__'


class FileInfoSerializer(serializers.ModelSerializer):
    """文件信息序列化器"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    uploader_name = serializers.CharField(source='uploader.username', read_only=True)
    file_size_display = serializers.SerializerMethodField()
    
    class Meta:
        model = FileInfo
        fields = '__all__'
    
    def get_file_size_display(self, obj):
        """格式化文件大小显示"""
        size = obj.file_size
        if size < 1024:
            return f"{size} B"
        elif size < 1024 * 1024:
            return f"{size / 1024:.1f} KB"
        elif size < 1024 * 1024 * 1024:
            return f"{size / (1024 * 1024):.1f} MB"
        else:
            return f"{size / (1024 * 1024 * 1024):.1f} GB"


class FileCategorySerializer(serializers.ModelSerializer):
    """文件分类序列化器"""
    parent_name = serializers.CharField(source='parent.name', read_only=True)
    
    class Meta:
        model = FileCategory
        fields = '__all__'


class OperationLogSerializer(serializers.ModelSerializer):
    """操作日志序列化器"""
    
    class Meta:
        model = OperationLog
        fields = '__all__'


class LoginLogSerializer(serializers.ModelSerializer):
    """登录日志序列化器"""
    
    class Meta:
        model = LoginLog
        fields = '__all__'


class SystemLogSerializer(serializers.ModelSerializer):
    """系统日志序列化器"""
    
    class Meta:
        model = SystemLog
        fields = '__all__'


class DictTypeSerializer(serializers.ModelSerializer):
    """字典类型序列化器"""
    item_count = serializers.SerializerMethodField()
    
    class Meta:
        model = DictType
        fields = '__all__'
    
    def get_item_count(self, obj):
        return obj.dictitem_set.count()


class DictItemSerializer(serializers.ModelSerializer):
    """字典项序列化器"""
    dict_type_name = serializers.CharField(source='dict_type.name', read_only=True)
    
    class Meta:
        model = DictItem
        fields = '__all__'


class TenantSerializer(serializers.ModelSerializer):
    """租户序列化器"""
    
    class Meta:
        model = Tenant
        fields = '__all__'
