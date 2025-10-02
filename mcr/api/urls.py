#api/urls.py

from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CorporationViewSet, ComplaintRaiserViewSet, ComplaintViewSet, login_corporation, login_raiser

router = DefaultRouter()
router.register(r'corporations', CorporationViewSet)
router.register(r'raisers', ComplaintRaiserViewSet)
router.register(r'complaints', ComplaintViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('login_corporation/', login_corporation, name='login_corporation'),
    path('login_raiser/', login_raiser, name='login_raiser'),
]
