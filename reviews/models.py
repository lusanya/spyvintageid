from django.db import models
from django.conf import settings

class Review(models.Model):
    RATING_CHOICES = [(i, f"{'⭐'*i}") for i in range(1, 6)]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.user} ({self.rating} stars)"
