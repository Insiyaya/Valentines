from rest_framework import serializers
from django.db import models
from django.contrib.auth.models import User

class MenuItemSchema(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class OrderSchema(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    menu_items = models.ManyToManyField(MenuItemSchema)
    status = models.CharField(max_length=50, choices=[('Pending', 'Pending'), ('Completed', 'Completed')])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} by {self.user.username}"

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItemSchema
        fields = ['id', 'name', 'description', 'price']

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderSchema
        fields = ['id', 'user', 'menu_items', 'status', 'created_at']
