from django.shortcuts import render
from rest_framework import permissions, generics
from rest_framework.views import APIView
from django.contrib.auth import login , logout
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import *


