from django.db import models
from events.models import Event
import qrcode
from io import BytesIO
from django.core.files import File
from PIL import Image

class Guest(models.Model):
    RSVP_CHOICES = [
        ('pending', 'Pending'),
        ('attending', 'Attending'),
        ('not_attending', 'Not Attending'),
    ]
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='guests')
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    rsvp_status = models.CharField(max_length=20, choices=RSVP_CHOICES, default='pending')
    attendance_status = models.BooleanField(default=False)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True)

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new and not self.qr_code:
            qr_data = f"guest_id:{self.id},event_id:{self.event.id}"
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(qr_data)
            qr.make(fit=True)
            img = qr.make_image(fill_color='black', back_color='white')
            
            buffer = BytesIO()
            img.save(buffer, format='PNG')
            filename = f"qr_{self.name}_{self.event.id}.png"
            self.qr_code.save(filename, File(buffer), save=True)

    def __str__(self):
        return f"{self.name} - {self.event.name}"
