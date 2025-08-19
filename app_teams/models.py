from django.db import models

# Create your models here.
class Team(models.Model):
    TEAM_TYPE = [
        ('men', 'MEN'),
        ('woman', 'WOMAN'),
    ]
    name = models.CharField(max_length=60)
    logo_image = models.CharField(max_length=60)
    acronym = models.CharField(max_length=30)
    team_type = models.CharField(max_length=10, choices=TEAM_TYPE, default='men')

    def __str__(self):
        return f'{self.name} ({self.team_type})'
    

class Player(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=30)
    date_of_birth = models.DateField()
    shirt_number = models.CharField(max_length=2)
    position = models.CharField(max_length=20)
    personal_info = models.TextField()
    image_1 = models.CharField(max_length=30)
    image_2 = models.CharField(max_length=30)
    is_stay = models.BooleanField(default=True)
    #relationship
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.first_name}-{self.last_name}: number {self.shirt_number}'

class Staff(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=30)
    position = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    personal_info = models.TextField()
    image_1 = models.CharField(max_length=30)
    image_2 = models.CharField(max_length=30)
    is_stay = models.BooleanField(default=True)
    #relationship
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.first_name}-{self.last_name}: {self.position}'