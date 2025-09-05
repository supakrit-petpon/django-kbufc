from .models import Match, MatchDiscipline, MatchLineup, MatchSubstitution
from django.views.generic.detail import DetailView
from django.db.models import Case, Value, When, IntegerField

from app_matchs.models import MatchScore

class MatchViews(DetailView):
    template_name = 'app_matchs/match.html'
    model = Match
    context_object_name = "match"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        match_id = self.kwargs.get("pk")   

        if match_id:
            #match score
            match_scores = MatchScore.objects.filter(match_id=match_id).order_by('minutes')
            
            our_score_list = [row for row in match_scores if (row.player_score_id is not None and row.is_own_goal == False) or (row.opponent_player_name is not None and row.is_own_goal == True)]
            opponents_score_list = [row for row in match_scores if (row.opponent_player_name is not None and row.is_own_goal == False) or (row.player_score_id is not None and row.is_own_goal == True)]

            context['our_score'] = len(our_score_list)
            context['opponents_score'] = len(opponents_score_list)

            context['our_score_list'] = our_score_list
            context['opponents_score_list'] = opponents_score_list

            #match lineups, sub
            position_order = {
                'goalkeepers': 1,
                'defenders': 2,
                'midfielders': 3,
                'forwards': 4
            }
            match_lineups = MatchLineup.objects.filter(match_id=match_id, is_starting=True).annotate(
                position_rank=Case(
                *[When(player__position=k, then=Value(v)) for k, v in position_order.items()],
                output_field=IntegerField())
            ).order_by('position_rank')

            match_substitutes = MatchLineup.objects.filter(match_id=match_id, is_starting=False).annotate(
                position_rank=Case(
                *[When(player__position=k, then=Value(v)) for k, v in position_order.items()],
                output_field=IntegerField())
            ).order_by('position_rank')

            context['starting'] = match_lineups
            context['substitutes'] = match_substitutes

            #match subsitution
            context['player_substitution'] = MatchSubstitution.objects.filter(match_id=match_id)

            #match discipline
            # context['player_discipline'] = MatchDiscipline.objects.filter(match_id=match_id)
            
            player_cards = {}
            players = match_lineups.union(match_substitutes)
            for p in players:
                y = MatchDiscipline.objects.filter(player=p.player, discipline_type="yellow").count()
                r = MatchDiscipline.objects.filter(player=p.player, discipline_type="red").count()

                if y >= 2:
                    player_cards[p.id] = "yellow-red"
                elif r >= 1:
                    player_cards[p.id] = "red"
                elif y == 1:
                    player_cards[p.id] = "yellow"
                else:
                    player_cards[p.id] = None
                    
            context["player_cards"] = player_cards


        return context