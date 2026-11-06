from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Produto(models.Model):
    name = models.CharField(max_length=400)
    sku = models.CharField(max_length=50)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    amount = models.IntegerField(default=0)
    min_stock = models.PositiveIntegerField(default=True)
    is_active = models.BooleanField(default=True)
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null= True, blank=True)

    def __str__(self):
        return f'sku:{self.sku} name:{self.name}'

    @property
    def lucro_unitario(self):
        lucro = self.sale_price - self.cost_price

        return(lucro / self.sale_price) * 100

    