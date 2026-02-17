from django.contrib import admin
from .models import gates, visitors, visits, users

admin.site.register(gates)
admin.site.register(visitors)
admin.site.register(visits)
admin.site.register(users)
