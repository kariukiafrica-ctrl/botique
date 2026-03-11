from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SellerViewSet, ProductViewSet, ProductVariantViewSet, InventoryViewSet, ReviewViewSet

router = DefaultRouter()
router.register('sellers', SellerViewSet)
router.register('products', ProductViewSet)
router.register('variants', ProductVariantViewSet)
router.register('inventory', InventoryViewSet)
router.register('reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
