from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Apartment, Room, Booking

def room_list(request):
    rooms = Room.objects.all()  
    return render(request, "booking/room_list.html", {"rooms": rooms})

def room_detail(request, id):
    room = get_object_or_404(Room, id=id)
    return render(request, "booking/room_detail.html", {"room": room})