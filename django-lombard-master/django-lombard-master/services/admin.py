from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = (
        'name', 
        'interest_rate', 
        'min_amount', 
        'max_amount', 
        'is_active', 
        'order'
    )
    list_editable = ('is_active', 'order')
    list_filter = ('is_active',)
    search_fields = ('name', 'short_description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Основное', {
            'fields': ('name', 'slug', 'is_active', 'order')
        }),
        ('Описание', {
            'fields': ('short_description', 'full_description')
        }),
        ('Условия', {
            'fields': (
                'interest_rate', 
                ('min_amount', 'max_amount'),
                ('min_term', 'max_term')
            )
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',) 
        }),
    )