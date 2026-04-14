# contacts/admin.py
from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('phone_primary', 'email', 'address_short',)
    search_fields = ('phone_primary', 'email', 'address')
    
    fieldsets = (
        ('Контакты', {
            'fields': ('phone_primary', 'email')
        }),
        ('Адрес', {
            'fields': ('address',)
        }),
        ('Режим работы', {
            'fields': ('work_hours_weekdays', 'work_hours_weekend')
        }),
    )
    
    def address_short(self, obj):
        return obj.address[:50] + '...' if len(obj.address) > 50 else obj.address
    address_short.short_description = 'Адрес'
    
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)