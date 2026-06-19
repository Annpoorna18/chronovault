from django.db import models
from mainapp.models import *
from adminapp.models import *

# Cart
class Cart(models.Model):
    user = models.OneToOneField(UserInfo, on_delete=models.CASCADE)
    def __str__(self):
        return f"Cart of {self.user.name}"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    watch = models.ForeignKey(Watch, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    def get_total_price(self):
        return self.watch.price * self.quantity


# Wishlist (NEW)
class Wishlist(models.Model):
    user = models.OneToOneField(UserInfo, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Wishlist of {self.user.name}"

class WishlistItem(models.Model):
    wishlist = models.ForeignKey(Wishlist, on_delete=models.CASCADE)
    watch = models.ForeignKey(Watch, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.watch.name} in wishlist"


# Orders
class Order(models.Model):
    user = models.ForeignKey(UserInfo, on_delete=models.CASCADE)
    ordered_at = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return f"Order {self.id} by {self.user.name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    watch = models.ForeignKey(Watch, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
