from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductListSerializer, ProductDetailSerializer, LuxuryProductSerializer
from django.db.models import Avg, Count, Sum, Window
from django.db.models import F
from rest_framework import permissions
from rest_framework.filters import SearchFilter , OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend


class ProductListAPIView(APIView):

    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        product = Product.objects.select_related('category', 'brand')
        serializer = ProductListSerializer(product, many=True)
        return Response(serializer.data)

class ProductDetailAPIView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, slug):
        Product.objects.filter(slug=slug).update(click_count=F('click_count') + 1)
        product = Product.objects.select_related('category', 'brand').prefetch_related('images', 'colors').get(slug=slug)
        serializer = ProductDetailSerializer(product)
        return Response(serializer.data)

class ProductLuxuryAPIView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        product = Product.objects.filter(is_available=True,is_special=True,is_luxury=True).annotate(average_price=Window(expression=Avg('price')))
        serializer = LuxuryProductSerializer(product, many=True)
        return Response(serializer.data)