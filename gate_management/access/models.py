from django.db import models
from django.contrib.auth.models import User

class Gate(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Person(models.Model):
    PERSON_TYPES = (
        ('VISITOR', 'Visitor'),
        ('STUDENT', 'Student'),
        ('STAFF', 'Staff'),
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    identifier = models.CharField(max_length=100, unique=True)
    person_type = models.CharField(max_length=10, choices=PERSON_TYPES)
    phone_number = models.CharField(max_length=20, blank=True)
    organization = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class VisitLog(models.Model):
    STATUS_CHOICES = (
        ('INSIDE', 'Inside'),
        ('EXITED', 'Exited'),
    )

    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    gate = models.ForeignKey(Gate, on_delete=models.CASCADE)
    entry_time = models.DateTimeField(auto_now_add=True)
    exit_time = models.DateTimeField(null=True, blank=True)
    purpose = models.TextField(blank=True)
    security_officer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='INSIDE')

    def __str__(self):
        return f"{self.person} - {self.status}"

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.status == 'INSIDE':
            if VisitLog.objects.filter(person=self.person, status='INSIDE').exclude(id=self.id).exists():
                raise ValidationError("This person is already inside.")

class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('SECURITY', 'Security'),
        ('STAFF', 'Staff'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    gate = models.ForeignKey(Gate, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"
