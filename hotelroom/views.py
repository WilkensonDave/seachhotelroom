from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views import View
from .models import *
from django.views.generic import ListView
# Create your views here.


class HomePage(View):
    def get(self, request):
        return render(request, "home.html")

class get_hotel_room(View):
    def get(self, request):
        try:
            all_hotels = HotelDb.objects.all()
            if request.GET.get('sort_by'):    
                sort_by_value = request.GET.get('sort_by')
                
                if sort_by_value == "asc":
                    all_hotels = all_hotels.order_by("hotel_price")
                    
                elif sort_by_value == "dsc":
                   all_hotels = all_hotels.order_by("-hotel_price")
                
                if request.GET.get("amount"):
                    amount = request.GET.get("amount")
                    all_hotels = all_hotels.filter(hotel_price__lte=amount)
            
            payload = []
            for item in all_hotels:
                payload.append({
                    "name":item.hotel_name,
                    "price": item.hotel_price,
                    "description":item.hotel_decription
                })
            
            return JsonResponse(payload, safe=False)
        except Exception as e:
            print(e)
        
        return JsonResponse({"message":'Something wrong has happened!'})