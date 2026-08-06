from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductListSerializer


class ProductListAPIView(APIView):


    def get(self, request):
        product = Product.objects.all()
        serializer = ProductListSerializer(product, many=True)
        return Response(serializer.data)