from django.db import models
# Create your models here.
class Produto(models.Model):
    name = models.CharField(max_length=400)
    sku = models.CharField(max_length=50)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    min_stock = models.PositiveIntegerField(default=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.sku} - {self.name}'
