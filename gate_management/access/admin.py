from django.contrib import admin
from .models import Gate, Person, VisitLog, UserProfile

admin.site.register(Gate)
admin.site.register(Person)
admin.site.register(VisitLog)
admin.site.register(UserProfile)
