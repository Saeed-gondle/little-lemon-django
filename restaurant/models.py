from django.db import models
from django.utils import timezone

class Menu(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    inventory = models.IntegerField(default=5)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return f'{self.title}: ${self.price:.2f}'
    
    class Meta:
        verbose_name = 'Menu Item'
        verbose_name_plural = 'Menu Items'

class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField(default=6)
    booking_date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f'{self.name}: {self.booking_date}'
    
    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings' 