from django.db import models
from clients.models import Client

class ItemCategory(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Название категории"
    )
    slug = models.SlugField(
        unique=True,
        verbose_name="URL"
    )
    description = models.TextField(
        verbose_name="Описание",
        blank=True
    )
    
    class Meta:
        verbose_name = "Категория имущества"
        verbose_name_plural = "Категории имущества"
    
    def __str__(self):
        return self.name

class Item(models.Model):
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name="Владелец"
    )
    category = models.ForeignKey(
        ItemCategory,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Категория"
    )
    
    name = models.CharField(
        max_length=200,
        verbose_name="Наименование"
    )
    description = models.TextField(
        verbose_name="Описание"
    )
    
    metal_type = models.CharField(
        max_length=50,
        verbose_name="Тип металла",
        blank=True,
        help_text="Например: золото 585, серебро 925"
    )

    weight = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name="Вес (граммы)",
        null=True,
        blank=True
    )
    
    brand = models.CharField(
        max_length=100,
        verbose_name="Бренд",
        blank=True
    )
    model = models.CharField(
        max_length=100,
        verbose_name="Модель",
        blank=True
    )
    serial_number = models.CharField(
        max_length=100,
        verbose_name="Серийный номер",
        blank=True
    )
    
    estimated_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Оценочная стоимость (₽)"
    )
    
    condition = models.TextField(
        verbose_name="Состояние",
        blank=True,
        help_text="Наличие дефектов, царапин, сколов"
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата приёма"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активно"
    )
    
    class Meta:
        verbose_name = "Залоговое имущество"
        verbose_name_plural = "Залоговое имущество"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.client.full_name})"
    
    def short_description(self):
        return self.description[:50] + '...' if len(self.description) > 50 else self.description
    short_description.short_description = "Описание"