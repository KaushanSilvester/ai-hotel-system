from django.contrib import admin
from .models import Room
from .models import Reservation
admin.site.register(Reservation)
admin.site.register(Room)