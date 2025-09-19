from collections import defaultdict
from django.views.generic import TemplateView
from datetime import datetime
from django.db.models import Q


from app_competitions.models import CompetitionSeason, Season
from app_matchs.models import Match, MatchDiscipline, MatchLineup, MatchScore, MatchSubstitution
from app_teams.models import Player, Staff

def appearances_count(player, start_year, competition_slug):
    if competition_slug and competition_slug != "all-competitions":
        started = MatchLineup.objects.filter(player=player,
                                              is_starting=True,
                                                match__competition_season__season__start_year=start_year,
                                                match__competition_season__competition__slug=competition_slug).filter(Q(match__match_status='ft')|Q(match__match_status='ft-ex'))\
                                            .values_list('id')
        
        subbeb = MatchSubstitution.objects.filter(player_in=player,
                                                  match__competition_season__season__start_year=start_year,
                                                  match__competition_season__competition__slug=competition_slug).filter(Q(match__match_status='ft')|Q(match__match_status='ft-ex'))\
                                            .values_list('id')
        
        appearances = len(list(started.union(subbeb)))
    else:
        started = MatchLineup.objects.filter(player=player, is_starting=True, match__competition_season__season__start_year=start_year)\
                                        .filter(Q(match__match_status='ft')|Q(match__match_status='ft-ex'))\
                                            .values_list('id')
        
        subbeb = MatchSubstitution.objects.filter(player_in=player, match__competition_season__season__start_year=start_year)\
                                        .filter(Q(match__match_status='ft')|Q(match__match_status='ft-ex'))\
                                            .values_list('id')
        
        appearances = len(list(started.union(subbeb)))
        

    return appearances


def minutes_count(player, start_year, competition_slug):
    
    total_minutes = 0

    # 1. Start by filtering the matches efficiently.
    base_filter = Q(competition_season__season__start_year=start_year)
    if competition_slug and competition_slug != "all-competitions":
        base_filter &= Q(competition_season__competition__slug=competition_slug)

    # Filter to get all the player's matches that ended in FT or FT-EX
    matches = Match.objects.filter(
        match_status__in=['ft', 'ft-ex']
    ).filter(base_filter)

    for match in matches:
        minutes_played_in_match = 0

        # 2. Get the player's discipline and substitution events for THIS specific match
        is_starting = MatchLineup.objects.filter(match=match, player=player, is_starting=True)
        sub_out = MatchSubstitution.objects.filter(match=match, player_out=player).first()
        sub_in = MatchSubstitution.objects.filter(match=match, player_in=player).first()
        disciplines = MatchDiscipline.objects.filter(match=match, player=player)

        # 3. Apply the logic for minutes played in this single match
        
        # A. Player substituted out
        if sub_out:
            # Player started and was subbed out. Minutes = minute of substitution.
            minutes_played_in_match = sub_out.minutes
        
        # B. Player gets a red card (or two yellows)
        elif disciplines.filter(discipline_type='red').exists() or disciplines.filter(discipline_type='yellow').count() >= 2:
            last_discipline = disciplines.order_by('minutes').last()
            
            # If the player was subbed in, minutes = time of red card - time of sub in.
            if sub_in:
                minutes_played_in_match = last_discipline.minutes - sub_in.minutes
            # If the player started, minutes = time of red card.
            else:
                minutes_played_in_match = last_discipline.minutes


        # C. Player was a substitute in and finished the match
        elif sub_in:
            if match.match_status == 'ft-ex':
                minutes_played_in_match = 120 - sub_in.minutes
            else:
                minutes_played_in_match = 90 - sub_in.minutes

        # D. Player was a full-time starter
        elif not sub_in and not sub_out and is_starting:
            if match.match_status == 'ft-ex':
                minutes_played_in_match = 120
            else:
                minutes_played_in_match = 90
        
        # 4. Add the minutes for this match to the total
        total_minutes += minutes_played_in_match

    return total_minutes

def get_appearances_statistics(player, start_year, competition_slug):

    if competition_slug and competition_slug != 'all-competitions':
        appearances = appearances_count(player, start_year, competition_slug)
        minutes = minutes_count(player, start_year, competition_slug)
        started = MatchLineup.objects.filter(player=player,
                                              is_starting=True,
                                                match__competition_season__season__start_year=start_year,
                                                ).filter(Q(match__match_status='ft') | Q(match__match_status='ft-ex')).values_list('id')
        sub_on = MatchSubstitution.objects.filter(player_in=player,
                                                   match__competition_season__season__start_year=start_year,
                                                   match__competition_season__competition__slug=competition_slug).values_list('id')
        sub_off = MatchSubstitution.objects.filter(player_out=player,
                                                    match__competition_season__season__start_year=start_year,
                                                    match__competition_season__competition__slug=competition_slug).values_list('id')
        return {
                'appearances': appearances,
                'minutes': minutes,
                'started': started.count(),
                'sub_on': sub_on.count(),
                'sub_off': sub_off.count()
            }
    else:
        appearances = appearances_count(player, start_year, competition_slug)
        minutes = minutes_count(player, start_year, competition_slug)
        started = MatchLineup.objects.filter(player=player, is_starting=True, match__competition_season__season__start_year=start_year).filter(Q(match__match_status='ft') | Q(match__match_status='ft-ex')).values_list('id')
        sub_on = MatchSubstitution.objects.filter(player_in=player, match__competition_season__season__start_year=start_year).values_list('id')
        sub_off = MatchSubstitution.objects.filter(player_out=player, match__competition_season__season__start_year=start_year).values_list('id')
        return {
                'appearances': appearances,
                'minutes': minutes,
                'started': started.count(),
                'sub_on': sub_on.count(),
                'sub_off': sub_off.count()
            }

def get_key_stas(player, start_year, competition_slug):

    if player.position != "goalkeepers":
        if competition_slug and competition_slug != 'all-competitions':
            match_scores = MatchScore.objects.filter(match__competition_season__season__start_year=start_year,
                                            match__competition_season__competition__slug=competition_slug)
            
            scores = match_scores.filter(player_score=player).values_list('id').count()
            assists = match_scores.filter(player_assist=player).values_list('id').count()
        else:
            match_scores = MatchScore.objects.filter(match__competition_season__season__start_year=start_year)
            
            scores = match_scores.filter(player_score=player).values_list('id').count()
            assists = match_scores.filter(player_assist=player).values_list('id').count()
        
        return {
            'scores' : scores,
            'assists': assists
        }
    else:
        if competition_slug and competition_slug != 'all-competitions':
            total_clean_sheets = 0
            matches  = Match.objects.filter(competition_season__season__start_year=start_year, 
                                            competition_season__competition__slug=competition_slug) \
                                    .filter(Q(match_status='ft') | Q(match_status='ft-ex'))
            for match in matches:
                starting_played = MatchLineup.objects.filter(player=player, match=match)
                subbed = MatchSubstitution.objects.filter(player_in=player, match=match)
                if starting_played or subbed:
                    match_score = MatchScore.objects.filter(match=match)
                    opponents_score = match_score.filter(
                        Q(opponent_player_name__isnull=False, is_own_goal=False) | Q(player_score__isnull=False, is_own_goal=True)
                    )
                    if not opponents_score:
                        total_clean_sheets += 1

        else:
            total_clean_sheets = 0
            matches  = Match.objects.filter(competition_season__season__start_year=start_year) \
                                    .filter(Q(match_status='ft') | Q(match_status='ft-ex'))
            for match in matches:
                starting_played = MatchLineup.objects.filter(player=player, match=match)
                subbed = MatchSubstitution.objects.filter(player_in=player, match=match)
                if starting_played or subbed:
                    match_score = MatchScore.objects.filter(match=match)
                    opponents_score = match_score.filter(
                        Q(opponent_player_name__isnull=False, is_own_goal=False) | Q(player_score__isnull=False, is_own_goal=True)
                    )
                    if not opponents_score:
                        total_clean_sheets += 1

        return {
            'clean_sheets': total_clean_sheets
        }

def get_discripline_stats(player, start_year, competition_slug):

    if competition_slug and competition_slug != 'all-competitions':
        matches_discripline = MatchDiscipline.objects.filter(
            match__competition_season__season__start_year = start_year,
            match__competition_season__competition__slug = competition_slug,
            player = player
        )
        yellow  = matches_discripline.filter(discipline_type='yellow').count()
        red  = matches_discripline.filter(discipline_type='red').count()
        
    else:
        matches_discripline = MatchDiscipline.objects.filter(
        match__competition_season__season__start_year = start_year,
        player = player
        )
        yellow  = matches_discripline.filter(discipline_type='yellow').count()
        red  = matches_discripline.filter(discipline_type='red').count()

    return {
        "yellow" : yellow,
        "red" : red
    }


# Create your views here.
class PlayersViews(TemplateView):
    model = Player
    template_name = "app_teams/players.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team_type = kwargs.get("team_type")

        if team_type:
            players = Player.objects.filter(is_stay=True, team__team_type__name=team_type).order_by('shirt_number')
            player_position = defaultdict(list)
            for player in players:
                positions = player.position
                player_position[positions].append(player)

            
        context['selected_team_type'] = team_type
        context["player_list"] = player_position.items()
        return context

class PlayersDetailsViews(TemplateView):
    model = Player
    template_name = "app_teams/player_details.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        player_name_slug = kwargs.get('slug')
        selected_season = kwargs.get('start_year')
        selected_competitions = kwargs.get('competitions_slug')
        
        player = Player.objects.filter(slug=player_name_slug).first()
        if player:
            #avaliable played season, competition
            joined_year = datetime.strptime(str(player.joined_date), "%Y-%m-%d")
            played_season = Season.objects.filter(start_year__gte=joined_year.year)

            if selected_season:
                competitions = CompetitionSeason.objects.filter(season__start_year=selected_season)
                appearances = get_appearances_statistics(player, selected_season, selected_competitions)
                key_stats = get_key_stas(player, selected_season, selected_competitions)
                discripline = get_discripline_stats(player, selected_season, selected_competitions)

            else:
                competitions = CompetitionSeason.objects.filter(season__start_year=played_season.first().start_year)
                last_season_year = Season.objects.latest('start_year')
                last_season_year = last_season_year.start_year
                appearances = get_appearances_statistics(player, last_season_year, selected_competitions)
                key_stats = get_key_stas(player, last_season_year, selected_competitions)
                discripline = get_discripline_stats(player, last_season_year, selected_competitions)

                      
        context['appearances'] = appearances
        context['key_stats'] = key_stats
        context['discripline'] = discripline
        context['seasons'] = played_season
        context['selected_start_year'] = selected_season
        context['competitions'] = competitions
        context['selected_competitions'] = selected_competitions
        context['player'] = player
        
        return context
    
class StaffsViews(TemplateView):
    pass
    model = Staff
    # template_name = "app_teams/players.html"