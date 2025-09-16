from django.contrib import admin
from .models import GeneratorConfig, GeneratorColumn


@admin.register(GeneratorConfig)
class GeneratorConfigAdmin(admin.ModelAdmin):
    list_display = ('table_name', 'class_name', 'function_name', 'module_name', 'function_author', 'is_active')
    list_filter = ('is_active', 'template_type', 'function_author')
    search_fields = ('table_name', 'class_name', 'function_name')
    ordering = ('table_name',)
    
    fieldsets = (
        ('表信息', {
            'fields': ('table_name', 'table_comment', 'class_name')
        }),
        ('生成配置', {
            'fields': ('package_name', 'module_name', 'business_name', 'function_name', 'function_author')
        }),
        ('生成选项', {
            'fields': ('gen_table', 'gen_model', 'gen_view', 'gen_template', 'gen_api', 'gen_form')
        }),
        ('模板选项', {
            'fields': ('template_type', 'tree_code', 'tree_parent_code', 'tree_name')
        }),
        ('其他', {
            'fields': ('tenant', 'remark', 'is_active')
        }),
    )


@admin.register(GeneratorColumn)
class GeneratorColumnAdmin(admin.ModelAdmin):
    list_display = ('config', 'column_name', 'java_type', 'html_type', 'is_pk', 'is_required', 'sort_order')
    list_filter = ('java_type', 'html_type', 'is_pk', 'is_required', 'is_list', 'is_query')
    search_fields = ('column_name', 'column_comment', 'config__table_name')
    ordering = ('config', 'sort_order', 'column_name')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('config', 'column_name', 'column_comment', 'column_type', 'java_type', 'java_field')
        }),
        ('表单选项', {
            'fields': ('is_pk', 'is_increment', 'is_required', 'is_insert', 'is_edit', 'is_list', 'is_query')
        }),
        ('显示选项', {
            'fields': ('query_type', 'html_type', 'dict_type')
        }),
        ('其他', {
            'fields': ('sort_order',)
        }),
    )
