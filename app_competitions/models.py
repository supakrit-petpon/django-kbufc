# models.py
from django.db import models
from datetime import datetime

def get_next_year():
    return datetime.now().year + 1

class Season(models.Model):
    name = models.CharField(max_length=9)
    start_year = models.IntegerField(default=datetime.now().year)
    end_year = models.IntegerField(default=get_next_year)

    def __str__(self):
        return self.name

class Competition(models.Model):
    name = models.CharField(max_length=100)
    logo_image = models.CharField(max_length=50)
    seasons = models.ManyToManyField(Season, through='CompetitionSeason', related_name='competitions')
    gender = models.CharField(max_length=10, choices=[('men','Men'),('woman','Woman')])

    def __str__(self):
        return self.name

class CompetitionSeason(models.Model):
    competition = models.ForeignKey(Competition, on_delete=models.CASCADE)
    season = models.ForeignKey(Season, on_delete=models.CASCADE)
