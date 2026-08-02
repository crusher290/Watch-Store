from django.db import models
from django.utils.translation import gettext_lazy as _
from .choices import *

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True

from django.db import models

class SluggedMixinModel(models.Model):
    slug = models.SlugField(max_length=255,unique=True)

    class Meta:
        abstract = True


class Category(BaseModel):
    title = models.CharField(max_length=40,unique=True)
    slug = models.SlugField(unique=True, max_length=60)

class Brand(BaseModel):
    name = models.CharField(max_length=40)
    meta_title = models.CharField(max_length=60)
    meta_description = models.TextField(max_length=200)

class Product(BaseModel, SluggedMixinModel):
    
    # foreign keys
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    # price and available
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_discount = models.BooleanField(default=False)
    is_available = models.BooleanField(default=False)
    is_special = models.BooleanField(default=False)
    #choice fields
    gender = models.CharField(max_length=20,choices=Gender.choices)
    origin = models.CharField(max_length=20,choices=Origin.choices )
    strapmaterial = models.CharField(max_length=20,choices=StrapMaterial.choices)
    usage = models.CharField(max_length=20,choices=Usage.choices)
    design = models.CharField(max_length=20,choices=Design.choices)
    engine = models.CharField(max_length=20,choices=Engine.choices)
    #other fields
    main_image = models.ImageField(upload_to="products/images/")
    features = models.JSONField(default=dict)
    is_luxury = models.BooleanField(default=False)
    description = models.TextField(max_length=300)
    meta_title = models.CharField(max_length=100)
    meta_description = models.TextField(max_length=300)
    stash = models.PositiveIntegerField(default=0)
    click_count = models.PositiveIntegerField(default=0)

class ProductImage(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='images')
    image = models.ImageField(upload_to="products/images/")

class ProductColor(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    color = models.CharField(max_length=30)
    hex_code = models.CharField(max_length=7)
