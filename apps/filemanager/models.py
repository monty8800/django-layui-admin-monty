import os
from django.db import models
from django.contrib.auth import get_user_model
from apps.core.models import BaseModel, TenantMixin

User = get_user_model()


class FileCategory(BaseModel, TenantMixin):
    """文件分类"""
    name = models.CharField('分类名称', max_length=100)
    code = models.CharField('分类编码', max_length=50)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name='父分类'
    )
    sort_order = models.IntegerField('排序', default=0)
    
    class Meta:
        db_table = 'file_category'
        verbose_name = '文件分类'
        verbose_name_plural = '文件分类'
        unique_together = ['tenant', 'code']
        ordering = ['sort_order', 'name']
        
    def __str__(self):
        return self.name


class FileInfo(BaseModel, TenantMixin):
    """文件信息"""
    FILE_TYPES = [
        ('image', '图片'),
        ('document', '文档'),
        ('video', '视频'),
        ('audio', '音频'),
        ('archive', '压缩包'),
        ('other', '其他'),
    ]
    
    original_name = models.CharField('原始文件名', max_length=255)
    file_name = models.CharField('存储文件名', max_length=255)
    file_path = models.CharField('文件路径', max_length=500)
    file_size = models.BigIntegerField('文件大小(字节)')
    file_type = models.CharField('文件类型', max_length=20, choices=FILE_TYPES)
    mime_type = models.CharField('MIME类型', max_length=100)
    file_ext = models.CharField('文件扩展名', max_length=10)
    md5_hash = models.CharField('MD5哈希', max_length=32, db_index=True)
    category = models.ForeignKey(
        FileCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='分类'
    )
    uploader = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='上传者')
    download_count = models.IntegerField('下载次数', default=0)
    is_public = models.BooleanField('公开访问', default=False)
    
    class Meta:
        db_table = 'file_info'
        verbose_name = '文件信息'
        verbose_name_plural = '文件管理'
        ordering = ['-created_at']
        
    def __str__(self):
        return self.original_name
        
    @property
    def file_size_display(self):
        """格式化文件大小显示"""
        size = self.file_size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
        
    def get_file_type_by_ext(self):
        """根据扩展名获取文件类型"""
        ext = self.file_ext.lower()
        
        image_exts = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg']
        document_exts = ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt']
        video_exts = ['.mp4', '.avi', '.mov', '.wmv', '.flv', '.mkv']
        audio_exts = ['.mp3', '.wav', '.flac', '.aac', '.ogg']
        archive_exts = ['.zip', '.rar', '.7z', '.tar', '.gz']
        
        if ext in image_exts:
            return 'image'
        elif ext in document_exts:
            return 'document'
        elif ext in video_exts:
            return 'video'
        elif ext in audio_exts:
            return 'audio'
        elif ext in archive_exts:
            return 'archive'
        else:
            return 'other'


class FileDownloadLog(BaseModel, TenantMixin):
    """文件下载日志"""
    file_info = models.ForeignKey(FileInfo, on_delete=models.CASCADE, verbose_name='文件')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='下载用户')
    ip_address = models.GenericIPAddressField('IP地址')
    user_agent = models.TextField('用户代理', blank=True)
    
    class Meta:
        db_table = 'file_download_log'
        verbose_name = '下载日志'
        verbose_name_plural = '下载日志'
        ordering = ['-created_at']
