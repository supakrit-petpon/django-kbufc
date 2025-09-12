from django.db import models
from django.utils.text import slugify

# Create your models here.
class TeamType(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=False, blank=True, null=True)

    class Meta:
        verbose_name = 'ประเภททีม'
        
    def __str__(self):
        return f'{self.name}'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

class Team(models.Model):
    TEAM_TYPE = [
        ('men', 'MEN'),
        ('woman', 'WOMAN'),
    ]
    name = models.CharField(max_length=60)
    logo_image = models.ImageField(
        upload_to="teams_logo/",
        blank=True,
        null=True
    )
    acronym = models.CharField(max_length=30)
    team_type = models.ForeignKey(TeamType, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'ทีม'
        unique_together = ('id', 'team_type')

    def __str__(self):
        return f'{self.name} ({self.team_type})'
    
    def save(self, *args, **kwargs):
        self.name = self.name.upper()
        self.acronym = self.acronym.upper()
        super().save(*args, **kwargs)
    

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
    slug = models.SlugField(unique=False, blank=True, null=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=30)
    gender = models.CharField(max_length=5, choices=GENDER, default='men')
    date_of_birth = models.DateField(help_text="รูปแบบเป็น ปี/เดือน/วัน")
    shirt_number = models.IntegerField()
    joined_date = models.DateField(help_text="รูปแบบเป็น ปี/เดือน/วัน")
    position = models.CharField(max_length=20, choices=POSITION)
    personal_info = models.TextField()
    profile_image = models.ImageField(blank=True, null=True, upload_to="players/profile/")
    details_image1 = models.ImageField(blank=True, null=True, upload_to="players/details_images/")
    # details_image2 = models.ImageField(blank=True, null=True, upload_to="players/details_images/")
    is_stay = models.BooleanField(default=True)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'นักเตะ'

    def __str__(self):
        return f'{self.first_name}-{self.last_name}: เบอร์ {self.shirt_number}: ({self.position}) ({self.gender})'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            full_name = ' '.join([self.first_name, self.last_name])
            self.slug = slugify(full_name)
            
        self.first_name = self.first_name.upper()
        self.last_name = self.last_name.upper()

        super().save(*args, **kwargs)

class Staff(models.Model):
    GENDER = [
        ('men', 'MEN'),
        ('woman', 'WOMAN'),
    ]
    slug = models.SlugField(unique=False, blank=True, null=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    nationality = models.CharField(max_length=30)
    gender = models.CharField(max_length=5, choices=GENDER, default='men')
    position = models.CharField(max_length=20)
    date_of_birth = models.DateField(help_text="รูปแบบเป็น ปี/เดือน/วัน")
    personal_info = models.TextField()
    profile_image = models.ImageField(null=True, blank=True, upload_to="staffs/profile/")
    details_image1 = models.ImageField(null=True, blank=True, upload_to="staffs/details_images/")
    details_image2 = models.ImageField(null=True, blank=True, upload_to="staffs/details_images/")
    is_stay = models.BooleanField(default=True)
    
    #relationship
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'สต๊าฟ'

    def __str__(self):
        return f'{self.first_name}-{self.last_name}: {self.position}'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            full_name = ' '.join([self.first_name, self.last_name])
            self.slug = slugify(full_name)

        self.first_name = self.first_name.upper()
        self.last_name = self.last_name.upper()

        super().save(*args, **kwargs)
