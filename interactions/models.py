from django.db import models
from accounts.models import Customer
from products.models import Product, BaseModel, SluggedMixinModel

class Comments(BaseModel):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name="comments")
    body = models.TextField(max_length=1000)

class WishList(BaseModel):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)