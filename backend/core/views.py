from rest_framework import permissions, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth import get_user_model

from .models import Reservation, Room
from .serializers import (
    CreateReservationSerializer,
    RegisterSerializer,
    ReservationSerializer,
    RoomSerializer,
)

User = get_user_model()


# 🔹 TEST API
@api_view(["GET"])
def test_api(request):
    return Response({"message": "API working"})


# 🔹 REGISTER USER
@api_view(["POST"])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        return Response(
            {
                "message": "User registered successfully",
                "user_id": user.id,
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 🔹 ROOM VIEW (READ ONLY)
class RoomViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Room.objects.filter(available=True)
    serializer_class = RoomSerializer


# 🔹 BOOK ROOM
@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def book_room(request):
    serializer = CreateReservationSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    reservation = Reservation.objects.create(
        user=request.user,
        room=serializer.validated_data["room"],
        check_in=serializer.validated_data["check_in"],
        check_out=serializer.validated_data["check_out"],
    )

    return Response(
        ReservationSerializer(reservation).data,
        status=status.HTTP_201_CREATED,
    )


# 🔹 MY RESERVATIONS
@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user).select_related("room")
    serializer = ReservationSerializer(reservations, many=True)
    return Response(serializer.data)