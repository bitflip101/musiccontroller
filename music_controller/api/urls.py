from django.urls import path
from api.views import apihome, RoomListCreateView, RoomRetrieveUpdateDestory

app_name = "api"
urlpatterns = [
    path("", apihome, name="api-home"),

    # Matches: /api/rooms/
    path("rooms/", RoomListCreateView.as_view(), name="room-list-create"),
    
    # Matches: /api/rooms/1/, /api/rooms/2/, ..etc
    path("rooms/<int:pk>/", RoomRetrieveUpdateDestory.as_view(), name="room-details"),
]