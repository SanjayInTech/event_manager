from django.db import models
from events.models import Event

class Vendor(models.Model):
    CATEGORY_CHOICES = [
        ('catering', 'Catering'),
        ('photography', 'Photography'),
        ('decoration', 'Decoration'),
        ('music', 'Music'),
    ]
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.DecimalField(max_digits=3, decimal_places=2) # 0.00 to 5.00
    is_approved = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.category})"

class Booking(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='bookings')
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.event.name} - {self.vendor.name}"
