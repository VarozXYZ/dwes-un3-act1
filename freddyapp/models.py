from django.db import models

# Create your models here.
class Parties(models.Model):
    name = models.CharField(max_length=50)
    attendants = models.IntegerField()

    def __str__(self):
        return self.name

class Animatronic(models.Model):
    name = models.CharField(max_length=50)
    ANIMALS = [
        ("BE", "Bear"),
        ("CH", "Chicken"),
        ("BU", "Bunny"),
        ("FO", "Fox")
    ]
    animal = models.CharField(max_length=2, choices=ANIMALS)
    build_date = models.DateField()
    decommissioned = models.BooleanField()
    parties = models.ManyToManyField(Parties, blank=True)

