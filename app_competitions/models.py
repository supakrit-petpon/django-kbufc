# models.py
from django.db import models
from datetime import datetime

from app_teams.models import Team

def get_next_year():
    return datetime.now().year + 1

class Season(models.Model):
    name = models.CharField(max_length=9)
    start_year = models.IntegerField(default=datetime.now().year)
    end_year = models.IntegerField(default=get_next_year)
    class Meta:
        verbose_name = "ฤดูกาลแข่งขัน"

    def __str__(self):
        return self.name

class Competition(models.Model):
    name = models.CharField(max_length=100)
    logo_image = models.CharField(max_length=50)
    seasons = models.ManyToManyField(Season, through='CompetitionSeason', related_name='competitions')
    gender = models.CharField(max_length=10, choices=[('men','Men'),('woman','Woman')])

    def __str__(self):
        return f"{self.name} ({self.gender})"

#ตารางเชื่อม Competition <-> Season เพื่อบอกว่า รายการนี้เล่นใน seaeson ไหน
class CompetitionSeason(models.Model):
    competition = models.ForeignKey(Competition, on_delete=models.CASCADE)
    season = models.ForeignKey(Season, on_delete=models.CASCADE)
    class Meta:
        unique_together = ('season', 'competition')  # ป้องกันให้ season+competition ซ้ำไม่ได้
        verbose_name = "รายการแข่งขัน"
        
    def __str__(self):
        return f"{self.competition.name} - {self.season.name}"

#ตารางเชื่อม CompetitionSeason <-> Team เพื่อบอกว่า รายการนี้ใน season นี้ ทีมใดเข้าร่วมบ้าง
class CompetitionSeasonTeam(models.Model):
    competition_season = models.ForeignKey(CompetitionSeason, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('team', 'competition_season')  # ป้องกันให้ team+competition_season ซ้ำไม่ได้
    def __str__(self):
        return f"{self.team.name}({self.team.team_type})"