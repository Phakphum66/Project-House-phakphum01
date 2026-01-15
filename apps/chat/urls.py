from django.urls import path

from .views import ChatRoomCreateView, ChatRoomListView, room_detail_view

app_name = "chat"

urlpatterns = [
    path("", ChatRoomListView.as_view(), name="room_list"),
    path("add/", ChatRoomCreateView.as_view(), name="room_add"),
    path("<int:pk>/", room_detail_view, name="room_detail"),
]
