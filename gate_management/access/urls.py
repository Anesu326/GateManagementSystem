from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # This matches '/'
    path('entry/', views.record_entry, name='entry'),
    path('exit/', views.record_exit, name='exit'),
    path('daily-log/', views.daily_log, name='daily_log'),
]

