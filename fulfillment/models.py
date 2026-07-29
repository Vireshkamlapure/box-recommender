from django.db import models
import uuid
# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=255)

    length = models.PositiveIntegerField(help_text="Length in mm")
    width = models.PositiveIntegerField(help_text="Width in mm")
    height = models.PositiveIntegerField(help_text="Height in mm")

    weight = models.PositiveIntegerField(help_text="Weight in grams")

    @property
    def volume(self):
        """Returns the total volume of the product in cubic mm."""
        return self.length * self.width * self.height

    def __str__(self):
        return self.name

class Box(models.Model):
    name = models.CharField(max_length=255)
    
    internal_length = models.PositiveIntegerField(help_text="Internal length in mm")
    internal_width = models.PositiveIntegerField(help_text="Internal width in mm")
    internal_height = models.PositiveIntegerField(help_text="Internal height in mm")
    
    max_weight = models.PositiveIntegerField(help_text="Max weight in grams")
    
    cost = models.DecimalField(max_digits=6, decimal_places=2, help_text="Cost of the box")

    @property
    def volume(self):
        """Returns the internal volume of the box in cubic mm."""
        return self.internal_length * self.internal_width * self.internal_height

    def __str__(self):
        return f"{self.name} (${self.cost})"

class Order(models.Model):
    # Using UUIDs makes order IDs unguessable, a standard practice in ecommerce
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity}x {self.product.name}"