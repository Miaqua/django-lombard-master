from django.db import models
from django.utils.text import slugify

class Service(models.Model):
    name = models.CharField(
        max_length=200, 
        verbose_name="Название услуги"
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name="URL",
        help_text="Автоматически генерируется из названия"
    )
    short_description = models.CharField(
        max_length=300,
        verbose_name="Краткое описание"
    )
    full_description = models.TextField(
        verbose_name="Полное описание"
    )
    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Процентная ставка",
        help_text="в %",
        null=True,
        blank=True
    )
    min_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Минимальная сумма",
        null=True,
        blank=True
    )
    max_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Максимальная сумма",
        null=True,
        blank=True
    )
    min_term = models.PositiveIntegerField(
        verbose_name="Минимальный срок",
        help_text="в днях",
        null=True,
        blank=True
    )
    max_term = models.PositiveIntegerField(
        verbose_name="Максимальный срок",
        help_text="в днях",
        null=True,
        blank=True
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активно"
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name="Порядок"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)