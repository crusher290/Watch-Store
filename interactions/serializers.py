from rest_framework import serializers

class UserSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()

class CustomerSerializer(serializers.Serializer):
    user = UserSerializer()
    phone_number = serializers.CharField()

class ProductSerializer(serializers.Serializer):
    meta_title = serializers.CharField()
    slug = serializers.SlugField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    stash = serializers.IntegerField(min_value=0)
    main_image = serializers.ImageField()


class CommentSerializer(serializers.Serializer):
    body = serializers.CharField()
    created_at = serializers.DateTimeField(read_only=True)
    customer = CustomerSerializer()


class WishlistSerializer(serializers.Serializer):
    product = ProductSerializer()
    customer = CustomerSerializer()