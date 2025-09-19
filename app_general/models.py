from django.db import models

# Create your models here.
class Sponsor(models.Model):
    name = models.CharField(max_length=50 ,verbose_name = "ชื่อผู้สนับสนุน")
    image = models.ImageField(
        upload_to="sponsors/",
        verbose_name='โลโก้ของผู้สนับสนุน'
    )
    is_support = models.BooleanField(default=True)

    def __str__(self) -> str:
        return '{}'.format(self.name)