from django.db import models
from django.conf import settings

class Seller(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    seller = models.ForeignKey(Seller, related_name='products', on_delete=models.CASCADE)
    title = models.CharField(max_length=512)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class ProductVariant(models.Model):
    product = models.ForeignKey(Product, related_name='variants', on_delete=models.CASCADE)
    sku = models.CharField(max_length=128, unique=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    attributes = models.JSONField(default=dict)  # color, size, etc.

    def __str__(self):
        return f"{self.product.title} - {self.sku}"

class Inventory(models.Model):
    variant = models.OneToOneField(ProductVariant, related_name='inventory', on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)
    reserved = models.IntegerField(default=0)

    @property
    def available(self):
        return max(0, self.quantity - self.reserved)

class Listing(models.Model):
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE)
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    rank_score = models.FloatField(default=0.0)  # updated by recommendation/pricing engine

class Review(models.Model):
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    user_id = models.CharField(max_length=128)
    rating = models.IntegerField()
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
