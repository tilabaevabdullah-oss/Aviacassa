from django.urls import path
from . import views

urlpatterns = [
    path('', views.today_flights, name="today_flights"),
]
