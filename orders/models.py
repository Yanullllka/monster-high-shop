from django.db import models
from django.conf import settings
from dolls.models import Doll

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('processing', 'В обработке'),
        ('completed', 'Выполнен'),
        ('cancelled', 'Отменён'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders', verbose_name='Пользователь')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    address = models.TextField('Адрес доставки')
    phone = models.CharField('Телефон', max_length=20)
    comment = models.TextField('Комментарий к заказу', blank=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    total_price = models.DecimalField('Итоговая сумма', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f'Заказ #{self.id} от {self.user.username}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    doll = models.ForeignKey(Doll, on_delete=models.CASCADE, verbose_name='Кукла')
    quantity = models.PositiveIntegerField('Количество', default=1)
    price = models.DecimalField('Цена на момент покупки', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Товар в заказе'
        verbose_name_plural = 'Товары в заказе'

    def __str__(self):
        return f'{self.doll.name} x{self.quantity}'