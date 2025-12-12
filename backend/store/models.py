from django.db import models
from userauths.models import User
import uuid




# Customer Model
class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer')
    address = models.TextField()

    def __str__(self):
        return f"Customer: {self.user.full_name or self.user.email}"


# Courier Model
class Courier(models.Model):
    name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)
    vehicle_type = models.CharField(max_length=50, choices=[
        ('bike', 'Bike'),
        ('car', 'Car'),
        ('truck', 'Truck'),
    ])
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# Package Model
class Parcel(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    tracking_number = models.CharField(max_length=20, unique=True, default=uuid.uuid4().hex[:10].upper())
    sender_name = models.CharField(max_length=100)
    sender_address = models.TextField()
    sender_phone = models.CharField(max_length=15)  # Sender's phone number

    recipient_name = models.CharField(max_length=100)
    recipient_address = models.TextField()
    recipient_phone = models.CharField(max_length=15)  # Receiver's phone number

    weight = models.FloatField(help_text="Weight in kilograms")
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Parcel {self.tracking_number} ({self.status})"

class ParcelImage(models.Model):
    package = models.ForeignKey(Parcel, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='package_images/')
    description = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Image for package {self.package.id}"