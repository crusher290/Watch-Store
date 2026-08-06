from rest_framework import serializers
from interactions.serializers import CommentSerializer
from products.choices import *

class ProductImageSerializer(serializers.Serializer):
    image = serializers.ImageField()

class ProductColorSerializer(serializers.Serializer):
    color = serializers.CharField()
    hex_code = serializers.CharField()

class BrandSerializer(serializers.Serializer):
    name = serializers.CharField()

class CategorySerializer(serializers.Serializer):
    title = serializers.CharField()

class ProductListSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField()
    slug = serializers.SlugField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    brand = BrandSerializer()
    category = CategorySerializer()
    is_available = serializers.BooleanField()
    stash = serializers.IntegerField()


class ProductDetailSerializer(serializers.Serializer):
    '''this serializer will show detail to user'''
    id = serializers.IntegerField(read_only=True)
    slug = serializers.SlugField(read_only=True)
    click_count = serializers.IntegerField()
    images = ProductImageSerializer()
    colors = ProductColorSerializer()

    brand = BrandSerializer()
    category = CategorySerializer()
    commente = CommentSerializer(many=True)

    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    is_discount = serializers.BooleanField()
    is_available = serializers.BooleanField()
    is_special = serializers.BooleanField()

    gender = serializers.ChoiceField(choices=Gender.choices)
    origin = serializers.ChoiceField(choices=Origin.choices )
    strapmaterial = serializers.ChoiceField(choices=StrapMaterial.choices)
    usage = serializers.ChoiceField(choices=Usage.choices)
    design = serializers.ChoiceField(choices=Design.choices)
    engine = serializers.ChoiceField(choices=Engine.choices)

    main_image = serializers.ImageField()
    features = serializers.JSONField(default=dict)
    is_luxury = serializers.BooleanField(default=False)
    description = serializers.CharField(max_length=300)
    meta_title = serializers.CharField(max_length=100)
    meta_description = serializers.CharField(max_length=300)
    stash = serializers.IntegerField(default=0)



class LuxuryProductSerializer(serializers.Serializer):
    title = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    gender = serializers.ChoiceField(choices=Gender.choices)
    strapmaterial = serializers.ChoiceField(choices=StrapMaterial.choices)
    engine = serializers.ChoiceField(choices=Engine.choices)
    average_price = serializers.DecimalField(max_digits=10,decimal_places=2,read_only=True)