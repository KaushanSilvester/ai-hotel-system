from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    BookingViewSet,
    GuestViewSet,
    HotelViewSet,
    RoomViewSet,
    available_rooms,
    register_user,
    test_api,
)

router = DefaultRouter()
router.register("hotels", HotelViewSet)
router.register("rooms", RoomViewSet)
router.register("guests", GuestViewSet)
router.register("bookings", BookingViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("test/", test_api),
    path("register/", register_user),
    path("rooms/available/", available_rooms),
]