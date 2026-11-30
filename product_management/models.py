from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_delete

# Create your models here.
class Product(models.Model):

    product_name=models.CharField(max_length=200)

    product_code=models.CharField(max_length=200)

    CATEGORY_CHOICES=[
        ("electronics","electronics"),
        ("clothing","clothing"),
        ("food","food"),
        ("books","books")
    ]

    category=models.CharField(max_length=200,choices=CATEGORY_CHOICES,default="electronics")

    price=models.IntegerField()

    stock_quantity=models.IntegerField()

    image=models.ImageField(upload_to="products",null=True)

    user=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):

        return self.product_name

    def product_delete(sender,instance,**kwargs):

        post_delete.connect(product_delete,sender=Product)

        print("product is deleted")    


