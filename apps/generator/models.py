from django.db import models
from apps.core.models import BaseModel, TenantMixin


class GeneratorConfig(BaseModel, TenantMixin):
    """代码生成配置"""
    table_name = models.CharField('表名', max_length=100)
    table_comment = models.CharField('表注释', max_length=200, blank=True)
    class_name = models.CharField('类名', max_length=100)
    package_name = models.CharField('包名', max_length=100, default='apps')
    module_name = models.CharField('模块名', max_length=100)
    business_name = models.CharField('业务名', max_length=100)
    function_name = models.CharField('功能名', max_length=100)
    function_author = models.CharField('作者', max_length=50, default='system')
    
    # 生成选项
    gen_table = models.BooleanField('生成表', default=True)
    gen_model = models.BooleanField('生成模型', default=True)
    gen_view = models.BooleanField('生成视图', default=True)
    gen_template = models.BooleanField('生成模板', default=True)
    gen_api = models.BooleanField('生成API', default=True)
    gen_form = models.BooleanField('生成表单', default=True)
    
    # 模板选项
    template_type = models.CharField('模板类型', max_length=20, default='crud')
    tree_code = models.CharField('树编码字段', max_length=100, blank=True)
    tree_parent_code = models.CharField('树父编码字段', max_length=100, blank=True)
    tree_name = models.CharField('树名称字段', max_length=100, blank=True)
    
    class Meta:
        db_table = 'gen_config'
        verbose_name = '生成配置'
        verbose_name_plural = '生成配置'
        unique_together = ['tenant', 'table_name']
        
    def __str__(self):
        return f"{self.table_name} - {self.function_name}"


class GeneratorColumn(BaseModel):
    """代码生成字段配置"""
    JAVA_TYPES = [
        ('String', 'String'),
        ('Integer', 'Integer'),
        ('Long', 'Long'),
        ('Double', 'Double'),
        ('BigDecimal', 'BigDecimal'),
        ('Date', 'Date'),
        ('Boolean', 'Boolean'),
    ]
    
    QUERY_TYPES = [
        ('EQ', '等于'),
        ('NE', '不等于'),
        ('GT', '大于'),
        ('GTE', '大于等于'),
        ('LT', '小于'),
        ('LTE', '小于等于'),
        ('LIKE', '模糊查询'),
        ('BETWEEN', '范围查询'),
    ]
    
    HTML_TYPES = [
        ('input', '文本框'),
        ('textarea', '文本域'),
        ('select', '下拉框'),
        ('checkbox', '复选框'),
        ('radio', '单选框'),
        ('datetime', '日期时间'),
        ('upload', '文件上传'),
        ('editor', '富文本编辑器'),
    ]
    
    config = models.ForeignKey(GeneratorConfig, on_delete=models.CASCADE, verbose_name='生成配置')
    column_name = models.CharField('字段名', max_length=100)
    column_comment = models.CharField('字段注释', max_length=200, blank=True)
    column_type = models.CharField('字段类型', max_length=100)
    java_type = models.CharField('Java类型', max_length=50, choices=JAVA_TYPES)
    java_field = models.CharField('Java字段名', max_length=100)
    
    # 表单选项
    is_pk = models.BooleanField('主键', default=False)
    is_increment = models.BooleanField('自增', default=False)
    is_required = models.BooleanField('必填', default=False)
    is_insert = models.BooleanField('插入', default=True)
    is_edit = models.BooleanField('编辑', default=True)
    is_list = models.BooleanField('列表', default=True)
    is_query = models.BooleanField('查询', default=False)
    
    # 查询选项
    query_type = models.CharField('查询方式', max_length=20, choices=QUERY_TYPES, default='EQ')
    html_type = models.CharField('显示类型', max_length=20, choices=HTML_TYPES, default='input')
    dict_type = models.CharField('字典类型', max_length=100, blank=True)
    
    sort_order = models.IntegerField('排序', default=0)
    
    class Meta:
        db_table = 'gen_column'
        verbose_name = '生成字段'
        verbose_name_plural = '生成字段'
        ordering = ['sort_order', 'column_name']
        
    def __str__(self):
        return f"{self.column_name} - {self.column_comment}"
