from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from .models import Account, AccountImage   # ✅ only these two

def is_admin(user):
    return user.is_staff or user.is_superuser

@user_passes_test(is_admin)
def admin_dashboard(request):
    if request.method == "POST":
        title = request.POST["title"]
        price = request.POST["price"]
        urgency = request.POST.get("urgency", "Normal")
        status = request.POST.get("status", "Available")
        photos = request.FILES.getlist("photos")

        account = Account.objects.create(
            title=title,
            price=price,
            urgency=urgency,
            status=status,
            admin=request.user
        )

        for photo in photos[:6]:
            AccountImage.objects.create(account=account, image=photo)

        return redirect("home")

    accounts = Account.objects.all()
    return render(request, "admin_dashboard.html", {"accounts": accounts})


def marketplace(request):
    accounts = Account.objects.filter(status="Available")
    return render(request, "marketplace.html", {"accounts": accounts})


def edit_account(request, account_id):
    account = get_object_or_404(Account, id=account_id)
    if request.method == 'POST':
        account.price = request.POST.get('price')
        account.urgency = request.POST.get('urgency')
        account.status = request.POST.get('status')
        account.save()

        # Replace old photos with new ones
        if request.FILES.getlist('photos'):
            # delete existing extra photos
            account.images.all().delete()
            # add new photos
            for file in request.FILES.getlist('images')[:6]:
                AccountImage.objects.create(account=account, image=file)

        return redirect('admin_dashboard')
    return render(request, 'edit_account.html', {'account': account})

def mark_sold(request, account_id):
    account = get_object_or_404(Account, id=account_id)
    account.status = "Sold"
    account.save()
    return redirect("admin_dashboard")

def delete_account(request, id):
    account = get_object_or_404(Account, id=id)
    account.delete()
    return redirect('admin_dashboard')  # or wherever you want to go after deletion
