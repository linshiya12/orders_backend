from rest_framework import serializers
from .models import *

class OrderDetailsSerializer(serializers.ModelSerializer):
     class Meta:
        model= OrderMaster
        fields='__all__'

class ReturnMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model= ReturnMaster
        fields='__all__'
