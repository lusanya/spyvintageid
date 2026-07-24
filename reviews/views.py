from django.shortcuts import render
from .models import Review

def reviews(request):
    reviews = Review.objects.all().order_by('-created_at')
    return render(request, "reviews.html", {"reviews": reviews})
