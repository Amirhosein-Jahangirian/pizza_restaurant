# django imports
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# python imports
from decimal import Decimal, ROUND_HALF_EVEN


class Category(models.Model):
    title = models.CharField(max_length=125)

    def __str__(self):
        return f'{self.title}'


class Item(models.Model):
    name = models.CharField(max_length=100)
    ingredient = models.TextField(max_length=511, blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    discount = models.IntegerField(
        default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True)
    thumbnail = models.ImageField(upload_to='menu/')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_final_price(self):
        price = self.price
        if self.discount != 0:
            price *= Decimal(((100-(self.discount))/100))
            price = price.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)
            return price
        return self.price

    def __str__(self):
        return f'{self.name} - {self.category.title if self.category else "No Category"}'
