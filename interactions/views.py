from django.shortcuts import render
from products.models import BaseModel
from rest_framework.views import APIView
from rest_framework import permissions
from rest_framework.response import Response
from .models import WishList
from .serializers import WishlistSerializer

class WishListAPIView(APIView):

    def get(self, request):
        wish = WishList.objects.select_related('customer', 'product', 'customer__user')
        serializer = WishlistSerializer(wish, many=True)
        return Response(serializer.data)
    