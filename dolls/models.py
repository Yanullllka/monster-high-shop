from django.db import models
from django.urls import reverse

class Collection(models.Model):
    name = models.CharField('Название коллекции', max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField('Описание', blank=True)
    image = models.ImageField('Изображение коллекции', upload_to='collections/', blank=True, null=True)

    class Meta:
        verbose_name = 'Коллекция'
        verbose_name_plural = 'Коллекции'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('dolls:collection', args=[self.slug])


class Doll(models.Model):
    name = models.CharField('Имя куклы', max_length=200)
    slug = models.SlugField(unique=True)
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, related_name='dolls', verbose_name='Коллекция')
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    in_stock = models.BooleanField('В наличии', default=True)
    image = models.ImageField('Фото', upload_to='dolls/', blank=True, null=True)
    description = models.TextField('Описание')
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        verbose_name = 'Кукла'
        verbose_name_plural = 'Куклы'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} ({self.collection.name})'

    def get_absolute_url(self):
        return reverse('dolls:doll_detail', args=[self.slug])


class Like(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='likes')
    doll = models.ForeignKey(Doll, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Лайк'
        verbose_name_plural = 'Лайки'
        unique_together = ('user', 'doll')

    def __str__(self):
        return f'{self.user.username} ❤️ {self.doll.name}'