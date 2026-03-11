from rest_framework import viewsets
from .models import Order, OrderItem, Shipment, PaymentRecord
from .serializers import OrderSerializer, OrderItemSerializer, ShipmentSerializer, PaymentRecordSerializer
from rest_framework.response import Response
from rest_framework.decorators import action

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.prefetch_related('items').all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=['post'])
    def pay(self, request, pk=None):
        # Initiate payment flow (delegates to payments service)
        order = self.get_object()
        # enqueue payment event, or call payments API
        return Response({'status': 'payment_initiated'})

class ShipmentViewSet(viewsets.ModelViewSet):
    queryset = Shipment.objects.all()
    serializer_class = ShipmentSerializer

class PaymentRecordViewSet(viewsets.ModelViewSet):
    queryset = PaymentRecord.objects.all()
    serializer_class = PaymentRecordSerializer
