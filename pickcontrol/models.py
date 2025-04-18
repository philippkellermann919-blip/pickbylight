from django.db import models


class Box(models.Model):
    POSITION_CHOICES = [(i, f"Box {i}") for i in range(1, 10)]

    position = models.IntegerField(choices=POSITION_CHOICES, unique=True)
    form = models.CharField(max_length=50)    # z. B. 'quadratisch', 'rechteckig', 'Fahrgestell'
    color = models.CharField(max_length=20)   # z. B. 'rot', 'blau', 'grün', 'gelb'
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.form} {self.color} (Box {self.position})"


class Order(models.Model):
    name = models.CharField(max_length=100, default='Unnamed Order')
    created_at = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.name



class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    box = models.ForeignKey(Box, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.quantity}x {self.box}"
