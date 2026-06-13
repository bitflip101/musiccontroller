from django.urls import path, include
from rest_framework.routers import DefaultRouter 
from api.views import apihome, RoomView, RoomViewSet, RoomListCreate

# Creating a router and register viewsets with it.
router = DefaultRouter()
router.register(r'rooms', RoomViewSet, basename='room')


app_name = "api"
urlpatterns = [
    # Using "generics"
    path("", apihome, name="api-home"),
    path("listroom/", RoomView.as_view(), name="list-room"),
    path("createroom/", RoomListCreate.as_view(), name="create-room"),

    # Using viewsets
    path("", include(router.urls)),
]