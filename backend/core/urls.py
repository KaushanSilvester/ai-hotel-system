from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    RoomViewSet,
    book_room,
    my_reservations,
    register_user,
    test_api,
    available_rooms   # 🔥 ADD THIS BACK
)

router = DefaultRouter()
router.register("rooms", RoomViewSet, basename="rooms")

urlpatterns = [
    path("", include(router.urls)),
    path("test/", test_api),
    path("register/", register_user),
    path("rooms/available/", available_rooms),  # ✅ now valid
    path("book/", book_room),
    path("my-reservations/", my_reservations),
]