from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100)
    flag_url = models.URLField()

    def __str__(self):
        return self.name


class Flight(models.Model):
    date = models.DateField()
    from_country = models.ForeignKey(Country, related_name='departures', on_delete=models.CASCADE)
    to_country = models.ForeignKey(Country, related_name='arrivals', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.from_country} → {self.to_country} ({self.date})"
