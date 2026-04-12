from django.contrib.auth.models import User
from django.shortcuts import render
from django.utils.dateparse import parse_date
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Booking, Guest, Hotel, Room
from .serializers import BookingSerializer, GuestSerializer, HotelSerializer, RoomSerializer


@api_view(["GET"])
def home(request):
    return render(request, "index.html")


@api_view(["GET"])
def test_api(request):
    return Response({"message": "API working 🚀"})


@api_view(["POST"])
def register_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    email = request.data.get("email", "")

    if not username or not password:
        return Response(
            {"error": "username and password are required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if User.objects.filter(username=username).exists():
        return Response(
            {"error": "username already exists"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = User.objects.create_user(username=username, password=password, email=email)
    return Response(
        {"message": "user registered successfully", "user_id": user.id},
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
def available_rooms(request):
    check_in = parse_date(request.query_params.get("check_in", ""))
    check_out = parse_date(request.query_params.get("check_out", ""))

    if not check_in or not check_out:
        return Response(
            {"detail": "Provide valid check_in and check_out query params (YYYY-MM-DD)."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if check_in >= check_out:
        return Response(
            {"detail": "check_out must be after check_in."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    unavailable_ids = Booking.objects.filter(
        check_in__lt=check_out,
        check_out__gt=check_in,
    ).exclude(status=Booking.Status.CANCELLED).values_list("room_id", flat=True)

    rooms = Room.objects.filter(is_active=True).exclude(id__in=unavailable_ids).select_related("hotel")
    serializer = RoomSerializer(rooms, many=True)
    return Response(serializer.data)


class HotelViewSet(viewsets.ModelViewSet):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.select_related("hotel").all()
    serializer_class = RoomSerializer


class GuestViewSet(viewsets.ModelViewSet):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related("guest", "room", "room__hotel").all()
    serializer_class = BookingSerializer