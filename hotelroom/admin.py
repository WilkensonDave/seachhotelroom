from django.contrib import admin
from .models import HotelDb
# Register your models here.

class HotelAdmin(admin.ModelAdmin):
    list_display =[
        "hotel_name", "hotel_price", "created_at"
    ]
    list_filter = [
        "hotel_name", "hotel_price"
    ]

admin.site.register(HotelDb, HotelAdmin)