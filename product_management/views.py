from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from.serializers import RegisterSerializer
from rest_framework.response import Response
from.models import Product
from.serializers import ProductSerializer
from rest_framework import authentication,permissions
from product_management.permissions import Isowner

# Create your views here.
class SignupView(APIView):

    def post(self,request):

        form_data=request.data

        serializer_instance=RegisterSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class ProductListCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):

        auth_user=request.user   

        qs=Product.objects.filter(user=auth_user)

        serializer_instance=ProductSerializer(qs,many=True)

        return Response(serializer_instance.data)

    def post(self,request):

        auth_user=request.user
        
        form_data=request.data 

        serializer_instance=ProductSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(user=request.user)

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)   

class ProductRetrieveUpdateDeleteView(APIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[Isowner]

    def get(self,request,pk=None):

        qs=get_object_or_404(Product,id=pk)

        self.check_object_permissions(request,qs)

        serializer_instance=ProductSerializer(qs)

        return Response(serializer_instance.data)

    def put(self,request,pk=None):

        instance=get_object_or_404(Product,id=pk)

        self.check_object_permissions(request,instance)

        form_data=request.data

        serializer_instance=ProductSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

    def delete(self,request,pk=None):

        instance=get_object_or_404(Product,id=pk)

        self.check_object_permissions(request,instance)
        
        instance.delete()        
            






