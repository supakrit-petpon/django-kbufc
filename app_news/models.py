from django.db import models

from app_teams.models import TeamType

# Create your models here.
class News(models.Model):
    class Meta:
        verbose_name = "ข่าวสาร"

    title = models.CharField(max_length=50)
    sub_title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField()
    created_at = models.DateTimeField(auto_now_add=True)
    team_type = models.ForeignKey(TeamType, on_delete=models.CASCADE)


