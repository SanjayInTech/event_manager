from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=255)
    budget = models.DecimalField(max_digits=12, decimal_places=2)
    guest_count = models.PositiveIntegerField()
    predicted_budget = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.predicted_budget:
            # Simple prediction logic: guest_count * 800 (Indian context per person cost ₹800)
            self.predicted_budget = self.guest_count * 800
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
