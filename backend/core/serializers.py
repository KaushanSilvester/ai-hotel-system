from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Reservation, Room


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["id", "room_type", "price", "capacity", "available"]


class ReservationSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")
    room_detail = RoomSerializer(source="room", read_only=True)

    class Meta:
        model = Reservation
        fields = ["id", "user", "room", "room_detail", "check_in", "check_out"]


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "email", "password"]
        extra_kwargs = {"password": {"write_only": True}, "email": {"required": False}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class CreateReservationSerializer(serializers.Serializer):
    room = serializers.PrimaryKeyRelatedField(queryset=Room.objects.filter(available=True))
    check_in = serializers.DateField()
    check_out = serializers.DateField()

    def validate(self, attrs):
        if attrs["check_in"] >= attrs["check_out"]:
            raise serializers.ValidationError("check_out must be after check_in.")

        room = attrs["room"]
        has_overlap = Reservation.objects.filter(
            room=room,
            check_in__lt=attrs["check_out"],
            check_out__gt=attrs["check_in"],
        ).exists()
        if has_overlap:
            raise serializers.ValidationError("Room already booked for selected dates.")

        return attrs