from django.contrib import admin
from .models import Menu, Booking

# In dono lines se Menu aur Booking hamare Admin panel mein dikhne lagenge
admin.site.register(Menu)
admin.site.register(Booking)