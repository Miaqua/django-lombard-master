from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'client_name', 
        'rating_stars', 
        'short_text', 
        'is_published', 
        'created_at'
    )
    list_editable = ('is_published',)
    list_filter = ('is_published', 'rating', 'created_at')
    search_fields = ('client_name', 'text', 'client_phone')
    readonly_fields = ('created_at',)
    
    actions = ['publish_reviews', 'unpublish_reviews']
    
    fieldsets = (
        ('Клиент', {
            'fields': ('client_name', 'client_phone')
        }),
        ('Отзыв', {
            'fields': ('text', 'rating', 'is_published')
        }),
        ('Даты', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def rating_stars(self, obj):
        stars = '★' * obj.rating + '☆' * (5 - obj.rating)
        return f'{stars} ({obj.rating})'
    rating_stars.short_description = 'Оценка'
    
    def short_text(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    short_text.short_description = 'Отзыв'
    
    def publish_reviews(self, request, queryset):
        queryset.update(is_published=True)
    publish_reviews.short_description = "Опубликовать выбранные отзывы"
    
    def unpublish_reviews(self, request, queryset):
        queryset.update(is_published=False)
    unpublish_reviews.short_description = "Снять с публикации"