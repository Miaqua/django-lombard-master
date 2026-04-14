from django.db import models
from django.contrib.auth.models import User

class Client(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='client_profile',
        verbose_name="Пользователь"
    )
    
    full_name = models.CharField(
        max_length=200,
        verbose_name="ФИО"
    )
    phone = models.CharField(
        max_length=20,
        verbose_name="Телефон",
        unique=True
    )
    email = models.EmailField(
        verbose_name="Email",
        blank=True
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата регистрации"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Активный клиент"
    )
    
    class Meta:
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['phone']),
            models.Index(fields=['full_name']),
        ]
    
    def __str__(self):
        return f"{self.full_name} ({self.phone})"
    
    def active_contracts_count(self):
        return self.contracts.filter(status='active').count()
    active_contracts_count.short_description = "Активных договоров"
    
    def total_debt(self):
        total = 0
        for contract in self.contracts.filter(status='active'):
            total += contract.current_debt()
        return total
    total_debt.short_description = "Текущий долг"