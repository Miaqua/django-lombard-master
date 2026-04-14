from django.db import models

class Contact(models.Model):
    phone_primary = models.CharField(
        max_length=20,
        verbose_name="Телефон"
    )
    email = models.EmailField(
        verbose_name="Email"
    )
    address = models.CharField(
        max_length=300,
        verbose_name="Адрес"
    )
    work_hours_weekdays = models.CharField(
        max_length=100,
        verbose_name="Часы работы в будни",
        default="09:00 - 20:00"
    )
    work_hours_weekend = models.CharField(
        max_length=100,
        verbose_name="Часы работы в выходные",
        default="10:00 - 18:00"
    )

    class Meta:
        verbose_name = "Контакты"
        verbose_name_plural = "Контакты"
    
    def __str__(self):
        return f"Контакты: {self.phone_primary}"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
    