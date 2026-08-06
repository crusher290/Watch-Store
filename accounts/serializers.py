from rest_framework import serializers


class UserSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()


class CustomerSerializer(serializers.Serializer):
    user = UserSerializer()
    phone_number = serializers.CharField()