from django.urls import path
from . import views

urlpatterns = [
    path("", views.HomePage.as_view()),
    path("api/get_GFG/", views.get_hotel_room.as_view())
]


