from django.db import models
from datetime import datetime

# Create your models here.

class OrderMaster(models.Model):
    product_id=models.IntegerField()
    product_name= models.CharField(max_length=100)
    qty= models.IntegerField()
    order_id= models.CharField(max_length=100)
    order_date= models.DateTimeField()
    def __str__(self):
        return self.order_id
    

class ReturnMaster(models.Model):
    order = models.ForeignKey(
        OrderMaster,
        on_delete=models.CASCADE,
        related_name="returns"
    )

    product_id = models.IntegerField()
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()

    return_date = models.DateTimeField(auto_now_add=True)
    return_reason = models.TextField()
