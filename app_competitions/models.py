# models.py
from django.db import models
from datetime import datetime
from django.utils.text import slugify
from app_teams.models import Team, TeamType

def get_next_year():
    return datetime.now().year + 1

def competition_dir_path(instance, filename):
     return 'competitions/competition_{0}/{1}'.format(instance.id, filename)

class Season(models.Model):
    name = models.CharField(max_length=9, verbose_name='ชื่อฤดูกาล')
    start_year = models.IntegerField(default=datetime.now().year, verbose_name='ปีที่เรื่ม')
    end_year = models.IntegerField(default=get_next_year, verbose_name='ปีที่สิ้นสุด')
    class Meta:
        verbose_name = "ฤดูกาลแข่งขัน"

    def __str__(self):
        return self.name

class Competition(models.Model):
    class Meta:
        verbose_name = "รายการแข่งขัน"
        
    name = models.CharField(max_length=100, verbose_name='ชื่อรายการแข่งขัน')
    slug = models.SlugField(unique=False, blank=True, null=True)
    logo_image = models.ImageField(
        upload_to=competition_dir_path, verbose_name='โลโก้ของรายการแข่งขัน'
    )
    seasons = models.ManyToManyField(Season, through='CompetitionSeason', related_name='competitions', verbose_name='ฤดูกาลที่')
    team_type = models.ForeignKey(TeamType, on_delete=models.CASCADE, verbose_name='ประเภททีม')
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        self.name = self.name.upper()
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.team_type})"

#ตารางเชื่อม Competition <-> Season เพื่อบอกว่า รายการนี้เล่นใน seaeson ไหน
class CompetitionSeason(models.Model):
    competition = models.ForeignKey(Competition, on_delete=models.CASCADE)
    season = models.ForeignKey(Season, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('season', 'competition')  # ป้องกันให้ season+competition ซ้ำไม่ได้
        verbose_name = "รายการแข่งขันภายในฤดูกาล"
        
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