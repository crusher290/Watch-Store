from django.urls import path, include
from .views import WishListAPIView
urlpatterns = [
    path('wishlist/', WishListAPIView.as_view())
]
