from django.db import models

# Booking Model
class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField()
    booking_date = models.DateTimeField()

    def __str__(self):
        return f"{self.name} - {self.booking_date}"

# Menu Model
class Menu(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    inventory = models.IntegerField()
    image = models.ImageField(upload_to='menu_images/', default='menu_images/default.jpg')

    def __str__(self):
        return f'{self.title} : {str(self.price)}'