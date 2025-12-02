import uuid
from django.db import models
from enums import FlightStatus, TicketStatus


# Create your models here.
class Countries(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=30)



class Airports(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    country = models.ForeignKey('Countries', on_delete=models.CASCADE)
    city = models.CharField(max_length=30)
    gates = models.PositiveIntegerField()
    airlines = models.ManyToManyField('Airlines', through='AirportAirlines', related_name='airport')



class Airlines(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    country = models.ForeignKey('Countries', on_delete=models.CASCADE)



class Runways(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    airport = models.ForeignKey('Airports', on_delete=models.CASCADE)
    name = models.CharField(max_length=5)
    length = models.FloatField()



class Planes(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=20)
    airline = models.ForeignKey('Airlines', on_delete=models.CASCADE)
    last_maintenance = models.DateField()
    next_maintenance = models.DateField()
    seats = models.PositiveIntegerField()
    fuel_volume = models.PositiveIntegerField()



class Flights(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    status = models.CharField(max_length=10, choices=FlightStatus.choices, default=FlightStatus.SCHEDULED)
    plane = models.ForeignKey('Planes', on_delete=models.CASCADE)
    origin = models.ForeignKey('Airports', on_delete=models.CASCADE, related_name='origin')
    destination = models.ForeignKey('Airports', on_delete=models.CASCADE, related_name='destination')
    departure = models.DateTimeField()
    arrival = models.DateTimeField()



class Tickets(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    status = models.CharField(max_length=10, choices=TicketStatus)
    flight = models.ForeignKey('Flights', on_delete=models.CASCADE)
    seat = models.PositiveIntegerField()
    gate = models.PositiveIntegerField()
    price = models.PositiveIntegerField()



class AirportAirlines(models.Model):
    airline = models.ForeignKey('Airlines', on_delete=models.CASCADE)
    airports = models.ForeignKey('Airports', on_delete=models.CASCADE)


