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
    competition_season = models.ForeignKey(CompetitionSeason, related_name="competition_matches", on_delete=models.CASCADE)
    home_team = ChainedForeignKey(
        CompetitionSeasonTeam,
        chained_field="competition_season",          
        chained_model_field="competition_season",        
        show_all=False,
        auto_choose=False,
        sort=True,
        related_name="home_matches",
        on_delete=models.CASCADE,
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
    )
    match_datetime = models.DateTimeField(help_text="รูปแบบเป็น ปี/เดือน/วัน")
    match_status = models.CharField(max_length=10, choices=MATCH_STATUS, default='ns')
    match_extra_time = models.PositiveSmallIntegerField(null=True, blank=True, help_text="ถ้าไม่มีการทดเวลาไม่ต้องใส่")
    stadium = models.CharField(max_length=100)
    match_image = models.ImageField(null=True, blank=True, upload_to="matchs/", help_text="สามารถใส่หลังจบแมตช์ได้")
    home_pen_score = models.CharField(max_length=10, null=True, blank=True, help_text="ใส่เมื่อมีการต่อเวลาและยิงจุดโทษ")
    away_pen_score = models.CharField(max_length=10, null=True, blank=True, help_text="ใส่เมื่อมีการต่อเวลาและยิงจุดโทษ")

    def __str__(self):
        formatted_date = self.match_datetime.strftime("%d-%M-%Y")
        return f"{self.home_team} vs {self.away_team} | {formatted_date} | {self.competition_season}"
    
class MatchLineup(models.Model):
    match = models.ForeignKey(Match, related_name='match_lineups', on_delete=models.CASCADE)
    player = models.ForeignKey(Player, related_name='match_players', on_delete=models.CASCADE, null=True)
    is_captain = models.BooleanField(default=False)
    is_starting = models.BooleanField(default=True)

    class Meta:
        unique_together = ('match', 'player')

class MatchSubstitution(models.Model):
    match = models.ForeignKey(Match, related_name='match_substitution', on_delete=models.CASCADE)
    player_in = models.ForeignKey(Player, related_name='player_in',
                                on_delete=models.SET_NULL, null=True, blank=True)
    player_out = models.ForeignKey(Player, related_name='player_out',
                                on_delete=models.SET_NULL, null=True, blank=True)
    minutes = models.PositiveSmallIntegerField()
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None)

    class Meta:
        unique_together = ('player_in', 'player_out')

class MatchScore(models.Model):
    match = models.ForeignKey(Match, related_name='match_score', on_delete=models.CASCADE)
    player_score = models.ForeignKey(Player, on_delete=models.SET_NULL, related_name='player_score',
                                    null=True, blank=True)

    player_assist = models.ForeignKey(Player, on_delete=models.SET_NULL, related_name='player_assist',
                                       null=True, blank=True)
    minutes = models.PositiveSmallIntegerField()
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None)
    opponent_player_name = models.CharField(null=True, blank=True, max_length=100,
                                            help_text="ใส่ข้อมูล(ชื่อจริง.นามสกุล) เช่น Supakrit.P")
    is_own_goal = models.BooleanField(default=False)


class MatchDiscipline(models.Model):
    DISCIPLINE_TYPE = [
        ('yellow', 'Yellow'),
        ('red', 'Red')
    ]
    match = models.ForeignKey(Match, related_name='match_discipline', on_delete=models.CASCADE)
    player = models.ForeignKey(Player, on_delete=models.SET_NULL, null=True, blank=True)
    discipline_type = models.CharField(max_length=10, choices=DISCIPLINE_TYPE)
    minutes = models.PositiveSmallIntegerField()
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None)
