from django.utils import timezone
from rest_framework import serializers
from enums import FlightStatus, TicketStatus, UserRoles
from models import Countries, Airports, Airlines, Runways, Planes, Flights, Tickets


class CountriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Countries
        fields = {
            'name',
        }

    def validate_name(self, value):
        if len(value) <= 30:
            raise serializers.ValidationError('Countries name too long')
        return value


class AirportsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Airports
        fields = {
            'name',
            'country',
            'city',
            'gates',
        }

    def validate_name(self, value):
        if len(value) <= 100:
            raise serializers.ValidationError('Airports name too long')
        return value

    def validate_city(self, value):
        if len(value) <= 30:
            raise serializers.ValidationError('Airports city too long')
        if Airports.objects.filter(city=value).exists():
            raise serializers.ValidationError('Airport already exists in this city')
        return value

    def validate_gates(self, value):
        if value < 1:
            raise serializers.ValidationError('There is at least one gate')
        return value


class AirlinesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Airlines
        fields = {
            'name',
            'country',
        }

    def validate_name(self, value):
        if len(value) <= 100:
            raise serializers.ValidationError('Airlines name too long')
        return value


class RunwaysSerializer(serializers.ModelSerializer):
    class Meta:
        model = Runways
        fields = {
            'airport',
            'name',
            'length',
        }

    def validate_name(self, value):
        if len(value) <= 5:
            raise serializers.ValidationError('Runways name too long')
        return value

    def validate_length(self, value):
        if len(value) <= 1:
            raise serializers.ValidationError('Runways length is too low')
        return value


class PlanesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Planes
        fields = {
            'name'
            'airline'
            'last_maintenance',
            'next_maintenance',
            'seats',
            'fuel_volume'
        }

    def validate_name(self, value):
        if len(value) <= 20:
            raise serializers.ValidationError('Planes name too long')
        return value

    def validate_last_maintenance(self, value):
        if value < timezone.now():
            raise serializers.ValidationError('Planes last maintenance must be in the past')

    def validate_next_maintenance(self, value):
        if value > timezone.now():
            raise serializers.ValidationError('Planes next maintenance must be in the future')

    def validate_seats(self, value):
        if value < 1:
            raise serializers.ValidationError('Planes seats must be greater than 0')
        return value

    def valiate_fuel_volume(self, value):
        if value < 1:
            raise serializers.ValidationError('Planes fuel volume must be greater than 0')
        return value


class FlightSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flights
        fields = {
            'status',
            'plane',
            'origin',
            'destination',
            'departure',
            'arrival',
        }

    def validate_status(self, value):
        if value not in FlightStatus.choices:
            raise serializers.ValidationError('Flight status must be one of {}'.format(FlightStatus.choices))
        return value

    def validate_origin(self, value):
        if not Airports.objects.filter(id=value).exists():
            raise serializers.ValidationError('Airport does not exist')
        return value

    def validate_destination(self, value):
        if not Airports.objects.filter(id=value).exists():
            raise serializers.ValidationError('Airport does not exist')
        return value


class TicketsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tickets
        fields = {
            'status',
            'flight',
            'seat',
            'gate',
            'price'
        }

    def validate_status(self, value):
        if value not in TicketStatus.choices:
            raise serializers.ValidationError('Ticket status must be one of {}'.format(TicketStatus.choices))
        return value

    def validate_flight(self, value):
        if not Flights.objects.filter(id=value).exists():
            raise serializers.ValidationError('Flight does not exist')
        return value

    def validate_seat(self, value):
        if value < 1:
            raise serializers.ValidationError('Ticket seat number must be greater than 0')
        return value

    def validate_gate(self, value):
        if value < 1:
            raise serializers.ValidationError('Gate must be greater than 0')
        return value

    def validate_price(self, value):
        if value < 1:
            raise serializers.ValidationError('Tickets price must be greater than 0')
        return value