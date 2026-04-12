from django.db import models
from django.contrib.auth.models import User   # 🔥 ADD THIS BACK

class Room(models.Model):
    room_type = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.IntegerField()
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.room_type


class Reservation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()

    def __str__(self):
        return f"{self.user.username} - {self.room.room_type}"  # ✅ fixed