from django.db import models

class TV(models.Model):
    name = models.CharField('Название', max_length=255)
    brand = models.CharField('Бренд', max_length=100)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    diagonal = models.PositiveIntegerField('Диагональ (дюймы)')
    resolution = models.CharField('Разрешение', max_length=50, default='4K')
    description = models.TextField('Описание', blank=True)
    image = models.ImageField('Изображение', upload_to='tvs/', blank=True, null=True)
    in_stock = models.BooleanField('В наличии', default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Телевизор'
        verbose_name_plural = 'Телевизоры'

    def __str__(self):
        return f'{self.brand} {self.name}'
