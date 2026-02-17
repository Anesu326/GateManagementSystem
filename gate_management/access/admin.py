from django.contrib import admin
from .models import Gate, Person, VisitLog

admin.site.register(Gate)
admin.site.register(Person)
admin.site.register(VisitLog)
