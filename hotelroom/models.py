from django.db import models
from django.core.validators import MaxLengthValidator, MinLengthValidator

# Create your models here.
class HotelDb(models.Model):
    hotel_name = models.CharField(null=False, max_length=200, unique=True)
    hotel_price = models.IntegerField()
    hotel_decription = models.TextField()
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    
    def __str__(self):
        return self.hotel_name
    
    