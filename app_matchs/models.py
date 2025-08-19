from django.db import models

from app_competitions.models import CompetitionSeasonTeam, CompetitionSeason
from app_teams.models import Player

# Create your models here.
class Match(models.Model):
    MATCH_STATUS = [
        ('ns', 'Not Started'),
        ('in', 'In Match'),
        ('ht', 'Haft Time'),
        ('ft', 'Full Time'),
        ('ex', 'Extra Time')
    ]

    home_team = models.ForeignKey(CompetitionSeasonTeam, related_name="home_matches", on_delete=models.CASCADE)
    away_team = models.ForeignKey(CompetitionSeasonTeam, related_name="away_matches", on_delete=models.CASCADE)
    match_datetime = models.DateTimeField()
    match_status = models.CharField(max_length=2, choices=MATCH_STATUS, default='ns')
    home_pen_score = models.CharField(max_length=10, null=True, blank=True)
    away_pen_score = models.CharField(max_length=10, null=True, blank=True)
    competition_season = models.ForeignKey(CompetitionSeason, related_name="competition_matches", on_delete=models.CASCADE)
    stadium = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.home_team} vs {self.away_team} ({self.match_datetime.date()})"
    
class MatchLineup(models.Model):
    match = models.ForeignKey(Match, related_name='match_lineups', on_delete=models.CASCADE)
    player = models.ForeignKey(Player, related_name='match_players', on_delete=models.CASCADE)
    start_minutes = models.PositiveSmallIntegerField()
    end_minutes = models.PositiveSmallIntegerField(null=True, blank=True, default=None)
    is_starting = models.BooleanField(default=True)

    class Meta:
        unique_together = ('match', 'player')

class MatchEvent(models.Model):
    EVENT_TYPE = [
        ('goal', 'Goal'),
        ('yellow', 'Yellow Card'),
        ('red', 'Red Card'),
        ('sub_in', 'Sub In'),
        ('sub_out', 'Sub Out'),
    ]
    match = models.ForeignKey(Match, related_name='match_events', on_delete=models.CASCADE)
    player = models.ForeignKey(Player, related_name='event_players',
                                on_delete=models.SET_NULL, null=True, blank=True)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPE)
    minutes = models.PositiveSmallIntegerField()
    extra_time = models.PositiveSmallIntegerField(null=True, blank=True, default=None)
    description = models.TextField(null=True, blank=True)
    player_opponent_name = models.CharField(max_length=50, null=True, blank=True)
    related_player = models.ForeignKey(Player, related_name='events_as_related',
                                on_delete=models.SET_NULL, null=True, blank=True)
