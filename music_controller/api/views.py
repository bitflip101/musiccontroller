from django.shortcuts import render
from rest_framework import generics, viewsets
from api.models import Room
from .serializers import RoomSerializer

def apihome(request):
    rooms = Room.objects.all()
    context = {"rooms": rooms}
    template = "api/api_index.html"
    return render(request, template, context)

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

class RoomView(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

class RoomListCreate(generics.CreateAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer


