from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('orderdetails/',OrderDetails.as_view(),name="orderdetails" ),
    path('orderdetails/<str:order_id>/', OrderDetails.as_view()), 
    path('returndetails/', ReturnDetails.as_view()), 
]
