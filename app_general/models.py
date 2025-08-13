from django.db import models

# Create your models here.
class Sponsor(models.Model):
    name = models.CharField(max_length=50)
    image_url = models.CharField(max_length=50)
    is_support = models.BooleanField(default=True)

    def __str__(self) -> str:
        return '{}'.format(self.name)