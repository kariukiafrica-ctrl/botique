from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrderViewSet, ShipmentViewSet, PaymentRecordViewSet

router = DefaultRouter()
router.register('orders', OrderViewSet)
router.register('shipments', ShipmentViewSet)
router.register('payments', PaymentRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
