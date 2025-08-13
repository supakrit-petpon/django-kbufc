from django.db import models

# Create your models here.
class News(models.Model):
    TEAM_TYPE = [
        ('men', 'MENS'),
        ('woman', 'WOMAN'),
    ]

    title = models.CharField(max_length=50)
    sub_title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.CharField(max_length=60)
    created_at = models.DateTimeField(auto_now_add=True)
    news_team_type = models.CharField(max_length=10, choices=TEAM_TYPE, default='men', db_index=True)


