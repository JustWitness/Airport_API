import uuid

from django.db import models
from enums import UserRoles

# Create your models here.
class Users(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(choices=UserRoles.choices)
    name = models.CharField(max_length=30)
    email = models.EmailField()
