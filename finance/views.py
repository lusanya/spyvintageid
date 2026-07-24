from django.shortcuts import render
from .models import Finance
from notifications.models import Notification

def dashboard(request):
    finance = Finance.objects.first()
    notifications = Notification.objects.all().order_by('-timestamp')
    return render(request, "dashboard.html", {"finance": finance, "notifications": notifications})
