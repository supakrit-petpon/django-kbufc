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

    class Meta:
        verbose_name = 'ทีม'

    def __str__(self):
        return f'{self.name} ({self.team_type})'
    

class Player(models.Model):
    GENDER = [
        ('men', 'MEN'),
        ('woman', 'WOMAN'),
    ]
    POSITION = [
        ('goalkeepers' ,'Goalkeepers'),
        ('defenders', 'Defenders'),
        ('midfielders', 'Midfielders'),
        ('forwards', 'Forwards'),
    ]
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=30)
    gender = models.CharField(max_length=5, choices=GENDER, default='men')
    date_of_birth = models.DateField()
    shirt_number = models.IntegerField(max_length=2)
    position = models.CharField(max_length=20, choices=POSITION)
    personal_info = models.TextField()
    profile_image = models.CharField(max_length=50)
    details_image1 = models.CharField(max_length=50, null=False)
    details_image2 = models.CharField(max_length=50, null=False)
    is_stay = models.BooleanField(default=True)
    #relationship
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'นักเตะ'

    def __str__(self):
        return f'{self.first_name}-{self.last_name}: เบอร์ {self.shirt_number}: ({self.gender})'

class Staff(models.Model):
    GENDER = [
        ('men', 'MEN'),
        ('woman', 'WOMAN'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=30)
    gender = models.CharField(max_length=5, choices=GENDER, default='men')
    position = models.CharField(max_length=20)
    date_of_birth = models.DateField()
    personal_info = models.TextField()
    profile_image = models.CharField(max_length=50)
    details_image1 = models.CharField(max_length=50, null=False)
    details_image2 = models.CharField(max_length=50, null=False)
    is_stay = models.BooleanField(default=True)
    
    #relationship
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'สต๊าฟ'

    def __str__(self):
        return f'{self.first_name}-{self.last_name}: {self.position}'