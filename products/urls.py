from django.urls import path, include
from .views import *

urlpatterns = [
    path('product/', ProductListAPIView.as_view()),
    path('productdetail/<slug:slug>/', ProductDetailAPIView.as_view()),
    path('productluxury/', ProductLuxuryAPIView.as_view())
]
