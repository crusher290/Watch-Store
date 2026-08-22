from typing import Any
from rest_framework_simplejwt.tokens import Token
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Customer
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import aauthenticate
from typing import Any


class UserSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()


class CustomerSerializer(serializers.Serializer):
    user = UserSerializer()
    phone_number = serializers.CharField()

