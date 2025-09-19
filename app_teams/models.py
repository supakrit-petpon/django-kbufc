from django.db import models
from django.utils.text import slugify

# Create your models here.
class TeamType(models.Model):
    name = models.CharField(max_length=50, verbose_name='ประเภททีม')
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
    name = models.CharField(max_length=60, verbose_name='ชื่อทีม')
    logo_image = models.ImageField(
        upload_to="teams_logo/",
        blank=True,
        null=True,
        verbose_name='โลโก้ทีม'
    )
    acronym = models.CharField(max_length=30, verbose_name='ชื่อย่อทีม')
    team_type = models.ForeignKey(TeamType, on_delete=models.CASCADE, verbose_name='ประเภททีม')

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
    first_name = models.CharField(max_length=50, verbose_name='ชื่อจริง')
    last_name = models.CharField(max_length=50, verbose_name='นามสกุล')
    nationality = models.CharField(max_length=30, verbose_name='สัญชาติ')
    gender = models.CharField(max_length=5, choices=GENDER, default='men', verbose_name='เพศ')
    date_of_birth = models.DateField(help_text="รูปแบบเป็น ปี/เดือน/วัน", verbose_name='วันเดือนปีเกิด')
    shirt_number = models.IntegerField(verbose_name='เบอร์เสื้อ')
    joined_date = models.DateField(help_text="รูปแบบเป็น ปี/เดือน/วัน", verbose_name='วันที่เข้วร่วมทีม')
    position = models.CharField(max_length=20, choices=POSITION, verbose_name='ตำแหน่ง')
    profile_image = models.ImageField(blank=True, null=True, upload_to="players/profile/", verbose_name='รูปโปรไฟล์')
    details_image1 = models.ImageField(blank=True, null=True, upload_to="players/details_images/", verbose_name='รูปรายละเอียดนักเตะ')
    is_stay = models.BooleanField(default=True, verbose_name='อยู่กับทีม')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, verbose_name='ทีม')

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
    first_name = models.CharField(max_length=50, verbose_name='ชื่อจริง')
    last_name = models.CharField(max_length=50, verbose_name='นามสกุล')
    nationality = models.CharField(max_length=30, verbose_name='สัญชาติ')
    gender = models.CharField(max_length=5, choices=GENDER, default='men', verbose_name='เพศ')
    position = models.CharField(max_length=20, verbose_name='ตำแหน่ง') 
    date_of_birth = models.DateField(help_text="รูปแบบเป็น ปี/เดือน/วัน", verbose_name='วันเดือนปีเกิด')
    profile_image = models.ImageField(null=True, blank=True, upload_to="staffs/profile/", verbose_name='รูปโปรไฟล์')
    details_image1 = models.ImageField(null=True, blank=True, upload_to="staffs/details_images/", verbose_name='รูปรายละเอียดสต้าฟ')
    is_stay = models.BooleanField(default=True, verbose_name='อยู่กับทีม')
    
    #relationship
    team = models.ForeignKey(Team, on_delete=models.CASCADE, verbose_name='ทีม')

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
