from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Review(models.Model):
    client_name = models.CharField(
        max_length=100,
        verbose_name="Имя клиента"
    )
    client_phone = models.CharField(
        max_length=20,
        verbose_name="Телефон",
        blank=True,
        help_text="Для связи, не публикуется"
    )
    text = models.TextField(
        verbose_name="Текст отзыва"
    )
    rating = models.PositiveSmallIntegerField(
        verbose_name="Оценка",
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        default=5,
        choices=[(i, f"{i} ★") for i in range(1, 6)]
    )
    is_published = models.BooleanField(
        default=False,
        verbose_name="Опубликован",
        help_text="Только опубликованные отзывы показываются на сайте"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата отзыва"
    )
    moderated_by = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Модератор"
    )
    moderated_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Дата модерации"
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        permissions = [
            ("can_moderate_reviews", "Может модерировать отзывы"),
        ]
    
    def save(self, *args, **kwargs):
        if self.is_published and not self.moderated_at:
            import datetime
            self.moderated_at = datetime.datetime.now()
        super().save(*args, **kwargs)