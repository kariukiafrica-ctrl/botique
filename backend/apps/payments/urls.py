from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .mpesa_gateway import MPesaClient

@api_view(['POST'])
def mpesa_pay(request):
    phone = request.data.get('phone')
    amount = request.data.get('amount')
    order_ref = request.data.get('order_ref')
    callback = request.data.get('callback')
    client = MPesaClient()
    result = client.initiate_payment(phone, amount, order_ref, callback)
    return Response(result)

urlpatterns = [
    path('mpesa/', mpesa_pay)
]
