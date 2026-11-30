from rest_framework import serializers
from product_management.models import Product
from django.contrib.auth.models import User

class ProductSerializer(serializers.ModelSerializer):

    user=serializers.StringRelatedField(read_only=True)

    class Meta:

        model=Product

        fields="__all__"

        read_only_fields=["id","user"]

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","password","email"]

    def create(self,validated_data):

        return User.objects.create_user(**validated_data)        

