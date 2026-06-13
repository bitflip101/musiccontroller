from django.shortcuts import render
from api.models import Room
from rest_framework import generics
from .serializers import RoomSerializer

def apihome(request):
    rooms = Room.objects.all()
    context = {"rooms": rooms}
    template = "api/api_index.html"
    return render(request, template, context)

# Handles Get (List) and POST (Create)
class RoomListCreateView(generics.ListCreateAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

# Handles Get (Retrieve), PUT/PATCH (Update), and DELETE (Destroy)
class RoomRetrieveUpdateDestory(generics.RetrieveUpdateDestroyAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    # lookup_field defaults to 'pk' (Primary Key / ID), which expects <int:pk> in URLs


