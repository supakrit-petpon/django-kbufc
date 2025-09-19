from django.db import models

from app_competitions.models import CompetitionSeasonTeam, CompetitionSeason
from app_teams.models import Player
from smart_selects.db_fields import ChainedForeignKey

# Create your models here.
class Match(models.Model):
    class Meta:
        verbose_name = 'แมตช์'

    MATCH_STATUS = [
        ('ns', 'การแข่งขันยังไม่เริ่ม'),
        ('in-ht', 'กำลังแข่งขันครึ่งแรก'),
        ('ht', 'หมดครึ่งเวลาแรก'),
        ('in-sd', 'กำลังแข่งขันครึ่งหลัง'),
        ('ft', 'จบเกม'),
        ('in-ex', 'กำลังแข่งขันต่อเวลาพิเศษ'),
        ('ft-ex', 'จบเกมแบบต่อเวลาพิเศษ')
    ]
    competition_season = models.ForeignKey(CompetitionSeason, related_name="competition_matches", on_delete=models.CASCADE, verbose_name='รายการแข่งขัน')
    home_team = ChainedForeignKey(
        CompetitionSeasonTeam,
        chained_field="competition_season",          
        chained_model_field="competition_season",        
        show_all=False,
        auto_choose=False,
        sort=True,
        related_name="home_matches",
        on_delete=models.CASCADE,
        verbose_name='ทีมเหย้า'
    )
    away_team = ChainedForeignKey(
        CompetitionSeasonTeam,
        chained_field="competition_season",
        chained_model_field="competition_season",
        show_all=False,
        auto_choose=False,
        sort=True,
        related_name="away_matches",
        on_delete=models.CASCADE,
        verbose_name='ทีมเยือน'
    )
    home_score = models.PositiveSmallIntegerField(default=0, verbose_name='สกอร์ทีมเหย้า')
    away_score = models.PositiveSmallIntegerField(default=0, verbose_name='สกอร์ทีมเยือน')
    match_datetime = models.DateTimeField(help_text="รูปแบบเป็น ปี/เดือน/วัน", verbose_name='วันเวลาที่แข่งขัน')
    match_status = models.CharField(max_length=10, choices=MATCH_STATUS, default='ns', verbose_name='สถานะของแมตช์การแข่งขัน')
    match_extra_time = models.PositiveSmallIntegerField(null=True, blank=True, help_text="ถ้าไม่มีการทดเวลาไม่ต้องใส่", verbose_name='นาทีทดเวลาพิเศษ')
    stadium = models.CharField(max_length=100, verbose_name='สนามแข่ง')
    match_image = models.ImageField(null=True, blank=True, upload_to="matchs/", help_text="สามารถใส่หลังจบแมตช์ได้", verbose_name='รูปบรรยากาศของแมตช์การแข่งขัน')
    home_pen_score = models.CharField(max_length=10, null=True, blank=True, help_text="ใส่เมื่อมีการต่อเวลาและยิงจุดโทษ", verbose_name='สกอร์การยิงจุกโทษทีมเหย้า')
    away_pen_score = models.CharField(max_length=10, null=True, blank=True, help_text="ใส่เมื่อมีการต่อเวลาและยิงจุดโทษ", verbose_name='สกอร์การยิงจุกโทษทีมเยือน')

    def __str__(self):
        formatted_date = self.match_datetime.strftime("%d-%M-%Y")
        return f"{self.home_team} vs {self.away_team} | {formatted_date} | {self.competition_season}"
    
class MatchLineup(models.Model):
    match = models.ForeignKey(Match, related_name='match_lineups', on_delete=models.CASCADE)
    player = models.ForeignKey(Player, related_name='match_players', on_delete=models.CASCADE, null=True, verbose_name='นักเตะ')
    is_captain = models.BooleanField(default=False, verbose_name='กัปตันทีม')
    is_starting = models.BooleanField(default=True, verbose_name='ผู้เล่นตัวจริง')

    class Meta:
        unique_together = ('match', 'player')
        
class MatchSubstitution(models.Model):
    match = models.ForeignKey(Match, related_name='match_substitution', on_delete=models.CASCADE)
    player_in = models.ForeignKey(Player, related_name='player_in',
                                on_delete=models.SET_NULL, null=True, blank=True, verbose_name='ผู้เล่นเข้า')
    player_out = models.ForeignKey(Player, related_name='player_out',
                                on_delete=models.SET_NULL, null=True, blank=True, verbose_name='ผู้เล่นออก')
    minutes = models.PositiveSmallIntegerField(verbose_name='นาทีที่')
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None, verbose_name='นาทีที่ทดเวลาพิเศษ')

    class Meta:
        unique_together = ('player_in', 'player_out')

class MatchScore(models.Model):
    match = models.ForeignKey(Match, related_name='match_score', on_delete=models.CASCADE)
    player_score = models.ForeignKey(Player, on_delete=models.SET_NULL, related_name='player_score',
                                    null=True, blank=True, verbose_name='ผู้เล่นที่ทำประตู')

    player_assist = models.ForeignKey(Player, on_delete=models.SET_NULL, related_name='player_assist',
                                       null=True, blank=True, verbose_name='ผู้เล่นที่แอสซิส')
    minutes = models.PositiveSmallIntegerField(verbose_name='นาทีที่')
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None, verbose_name='นาทีที่ทดเวลาพืเศษ')
    opponent_player_name = models.CharField(null=True, blank=True, max_length=100,
                                            help_text="ใส่ข้อมูล(ชื่อจริง.นามสกุล) เช่น Supakrit.P", verbose_name='ชื่อนักเตะฝ่ายตรงข้าม')
    is_own_goal = models.BooleanField(default=False, verbose_name='own goal')

class MatchDiscipline(models.Model):
    DISCIPLINE_TYPE = [
        ('yellow', 'Yellow'),
        ('red', 'Red')
    ]
    match = models.ForeignKey(Match, related_name='match_discipline', on_delete=models.CASCADE)
    player = models.ForeignKey(Player, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='นักเตะ')
    discipline_type = models.CharField(max_length=10, choices=DISCIPLINE_TYPE, verbose_name='ประเภทของการคาดโทษ')
    minutes = models.PositiveSmallIntegerField(verbose_name='นาทีที่')
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None, verbose_name='นาทีที่ทดเวลาพิเสษ')
