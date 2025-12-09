from django.shortcuts import render
from django.utils.timezone import now
from .models import Flight

def today_flights(request):
    today = now().date()

    flights = Flight.objects.filter(date=today)

    from_search = request.GET.get('from')
    to_search = request.GET.get('to')

    if from_search:
        flights = flights.filter(from_country__name__icontains=from_search)

    if to_search:
        flights = flights.filter(to_country__name__icontains=to_search)

    return render(request, "flights.html", {
        "flights": flights,
        "from_search": from_search or "",
        "to_search": to_search or "",
    })
