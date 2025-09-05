from django.db import models

from app_teams.models import TeamType

def news_directory_path(instance, filename):
    return 'news/{0}_{1}'.format(instance.created_at,filename)

# Create your models here.
class News(models.Model):
    class Meta:
        verbose_name = "ข่าวสาร"

    title = models.CharField(max_length=50,)
    sub_title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(
        upload_to=news_directory_path
    )
    created_at = models.DateTimeField(
        help_text="รูปแบบเป็น ปี/เดือน/วัน"
    )
    team_type = models.ForeignKey(TeamType, on_delete=models.CASCADE)


