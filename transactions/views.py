from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests
from .models import Transaction
from users.models import User
from accounts.models import Account

@api_view(['POST'])
def mpesa_payment(request):
    buyer_id = request.data['buyer_id']
    account_id = request.data['account_id']
    amount = request.data['amount']
    phone = request.data['phone']
    admin_id = request.data['admin_id']

    buyer = User.objects.get(id=buyer_id)
    account = Account.objects.get(id=account_id)
    admin = User.objects.get(id=admin_id)

    # Call M-Pesa Daraja API here (already integrated in your project)
    # After success, record transaction
    transaction = Transaction.objects.create(
        buyer=buyer,
        account=account,
        admin=admin,
        amount=amount,
        status="Pending"
    )

    # WhatsApp notification
    send_whatsapp(admin.phone, f"New payment request: Buyer {buyer.username} paid {amount} Ksh for Account {account.id}")

    return Response({"success": True, "message": "Payment request sent to M-Pesa and admin notified."})

def send_whatsapp(admin_phone, message):
    url = "https://graph.facebook.com/v17.0/<WHATSAPP_NUMBER_ID>/messages"
    headers = {"Authorization": "Bearer <ACCESS_TOKEN>"}
    data = {
        "messaging_product": "whatsapp",
        "to": admin_phone,
        "text": {"body": message}
    }
    requests.post(url, headers=headers, json=data)
