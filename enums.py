from django.db import models


class FlightStatus(models.TextChoices):
    SCHEDULED = 'SCHEDULED'
    BOARDING = 'BOARDING'
    DEPARTED = 'DEPARTED'
    DELAYED = 'DELAYED'
    CANCELLED = 'CANCELLED'


class TicketStatus(models.TextChoices):
    BOOKED = 'BOOKED'
    CANCELLED = 'CANCELLED'
    USED = 'USED'


class UserRoles(models.TextChoices):
    ADMIN = 'ADMIN'
    USER = 'USER'