from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.
class users(models.Model):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('SECURITY', 'Security')        
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    gate = models.ForeignKey('gates', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.user.username

class gates(models.Model):
    name = models.CharField(max_length=100, unique=True)
    location = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class visitors(models.Model):

    VISITOR = "VISITOR"
    STUDENT = "STUDENT"
    STAFF = "STAFF"

    PERSON_TYPES = [
        (VISITOR, "Visitor"),
        (STUDENT, "Student"),
        (STAFF, "Staff"),
    ]

    id = models.CharField(max_length=100)
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100, unique=True)
    national_id = models.CharField(max_length=20, choices=PERSON_TYPES)
    company = models.CharField(max_length=20, blank=True)
    

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class visits(models.Model):

    INSIDE = "INSIDE"
    EXITED = "EXITED"

    STATUS_CHOICES = [
        (INSIDE, "Inside"),
        (EXITED, "Exited"),
    ]

    id = models.CharField(max_length=100)
    visitor_id = models.ForeignKey(visitors, on_delete=models.CASCADE)
    gate_id = models.ForeignKey(gates, on_delete=models.PROTECT)
    entry_time = models.DateTimeField(default=timezone.now)
    exit_time = models.DateTimeField(null=True, blank=True)
    purpose = models.TextField(blank=True)
    security_officer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=INSIDE)

    class Meta:
        indexes = [
            models.Index(fields=["entry_time"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"{self.person} - {self.status}"
    
    def clean(self):
        if self.status == 'INSIDE':
            active_visit = visits.objects.filter(
                person=self.person,
                status='INSIDE'
            ).exclude(id=self.id).exists()

            if active_visit:
                raise ValidationError("This person is already inside.")
