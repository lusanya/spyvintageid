from django.db import models
from django.conf import settings

class Account(models.Model):
    URGENCY_CHOICES = [
        ('EMERGENCY', 'EMERGENCY'),
        ('Normal', 'Normal'),
        ('Spot Id','Spot id'),
        ('Personal Id','Personal Id')
    ]
    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Sold', 'Sold'),
        ('Booked','Booked')
    ]

    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    admin = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="accounts")
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='Normal')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Available')
    # main/cover image
    image = models.ImageField(upload_to='accounts/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.price} Ksh"


class AccountImage(models.Model):
    """Extra photos for an account"""
    account = models.ForeignKey(Account, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="accounts/photos/")

    def __str__(self):
        return f"Image for {self.account.title}"
