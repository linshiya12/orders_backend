from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import *
from rest_framework import status
from .models import *
# Create your views here.


class OrderDetails(APIView):
    def post(self,request):
        serializer=OrderDetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message":"ordercreated successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def get(self,request):
        order = OrderMaster.objects.all()
        serializer = OrderDetailsSerializer(order,many=True)
        return Response(serializer.data)
    
    def get(self, request, order_id):
        try:
            order = OrderMaster.objects.filter(order_id=order_id)
            serializer = OrderDetailsSerializer(order,many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response(
                {"error": "Order not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        
class ReturnDetails(APIView):
    def post(self,request):
        serializer=ReturnMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message":"returncreated successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    def get(self,request):
        retuendetails = ReturnMaster.objects.all()
        serializer = ReturnMasterSerializer(retuendetails,many=True)
        return Response(serializer.data)