from rest_framework import serializers
from django.core.validators import validate_email

from enums import UserRoles
from models import Users

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = {
            'role',
            'name',
            'email',
        }

    def validate_role(self, value):
        if value not in UserRoles.choices:
            raise serializers.ValidationError('Invalid role')
        return value

    def validate_name(self, value):
        if len(value) > 30:
            raise serializers.ValidationError('Name length is too big')
        return value

    def validate_email(self, value):
        return validate_email(value)
