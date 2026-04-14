from django.db import models
from django.utils import timezone
from clients.models import Client
from items.models import Item
from services.models import Service

class Contract(models.Model):
    
    STATUS_CHOICES = [
        ('active', 'В залоге (активен)'),
        ('paid', 'Выкуплен'),
        ('overdue', 'Просрочен'),
        ('foreclosed', 'Имущество перешло ломбарду'),
        ('cancelled', 'Отменён'),
    ]
    
    client = models.ForeignKey(
        Client,
        on_delete=models.PROTECT,
        related_name='contracts',
        verbose_name="Клиент"
    )
    item = models.ForeignKey(
        Item,
        on_delete=models.PROTECT,
        related_name='contracts',
        verbose_name="Залоговое имущество"
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.PROTECT,
        related_name='contracts',
        verbose_name="Услуга",
        null=True,
        blank=True
    )
    
    contract_number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Номер договора"
    )
    
    loan_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Сумма займа (₽)"
    )
    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Процентная ставка (% в день)"
    )
    
    issue_date = models.DateField(
        verbose_name="Дата выдачи",
        default=timezone.now
    )
    return_date = models.DateField(
        verbose_name="Дата возврата"
    )
    
    total_return = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Сумма к возврату",
        blank=True
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        verbose_name="Статус"
    )
    
    paid_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Фактически выплачено",
        default=0
    )
    paid_date = models.DateField(
        verbose_name="Дата выплаты",
        null=True,
        blank=True
    )
    
    created_by = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_contracts',
        verbose_name="Сотрудник"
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
        verbose_name = "Договор займа"
        verbose_name_plural = "Договоры займа"
        ordering = ['-issue_date']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['return_date']),
            models.Index(fields=['contract_number']),
        ]
        permissions = [
            ("can_change_status", "Может изменять статус договора"),
            ("can_view_overdue", "Может просматривать просроченные"),
        ]
    
    def __str__(self):
        return f"Договор №{self.contract_number} | {self.client.full_name} | {self.loan_amount}₽"
    
    def save(self, *args, **kwargs):
        if not self.total_return:
            days = (self.return_date - self.issue_date).days
            self.total_return = self.loan_amount * (1 + self.interest_rate/100 * days)
        super().save(*args, **kwargs)
    
    def current_debt(self):
        if self.status != 'active':
            return 0
        
        today = timezone.now().date()
        days_passed = (today - self.issue_date).days
        
        if days_passed < 0:
            days_passed = 0
        
        debt = self.loan_amount * (1 + self.interest_rate/100 * days_passed)
        
        if today > self.return_date:
            days_total = (self.return_date - self.issue_date).days
            debt = self.loan_amount * (1 + self.interest_rate/100 * days_total)
        
        return round(debt, 2)
    current_debt.short_description = "Текущий долг"
    
    def days_overdue(self):
        if self.status != 'active':
            return 0
        today = timezone.now().date()
        if today > self.return_date:
            return (today - self.return_date).days
        return 0
    days_overdue.short_description = "Дней просрочки"
    
    def is_overdue(self):
        return self.status == 'active' and timezone.now().date() > self.return_date
    
    def mark_as_paid(self):
        self.status = 'paid'
        self.paid_date = timezone.now().date()
        self.paid_amount = self.current_debt()
        self.save()

class ContractHistory(models.Model):
    contract = models.ForeignKey(
        Contract,
        on_delete=models.CASCADE,
        related_name='history',
        verbose_name="Договор"
    )
    status = models.CharField(
        max_length=20,
        choices=Contract.STATUS_CHOICES,
        verbose_name="Статус"
    )
    changed_by = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Изменил"
    )
    changed_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата изменения"
    )
    comment = models.TextField(
        verbose_name="Комментарий",
        blank=True
    )
    
    class Meta:
        verbose_name = "История договора"
        verbose_name_plural = "История договоров"
        ordering = ['-changed_at']
    
    def __str__(self):
        return f"{self.contract.contract_number} - {self.get_status_display()}"