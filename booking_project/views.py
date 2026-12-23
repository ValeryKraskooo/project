from django.shortcuts import render
from django.http import HttpResponse
from .models import Apartment, Room, Booking

def room_list(request):
    rooms = Room.objects.all()  
    return render(request, "booking/room_list.html", {"rooms": rooms})

