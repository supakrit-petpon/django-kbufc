from django.views.generic import TemplateView

from app_competitions.models import CompetitionSeason
from app_matchs.models import Match

# Create your views here.
class FixturesViews(TemplateView):
    template_name = 'app_fixtures/fixtures.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        team_type = kwargs.get('team_type') #get from path
        year = kwargs.get('start_year') #get from context processors
        selected_competitions = kwargs.get('competitions_slug')
        context['selected_team_type'] = team_type
        context['selected_competitions'] = selected_competitions
        context['selected_start_year'] = year
        
        seasons = (
            CompetitionSeason.objects
            # .filter(competition__team_type__name=team_type)
            .values("season__name", "season__start_year")
            .distinct()
        )
        competitions = CompetitionSeason.objects.filter(competition__team_type__name=team_type, season__start_year=year).values_list('competition__id', 'competition__name', 'competition__slug', named=True)
        print(f"team_type={team_type}")
        print(f"seasons={seasons}")
        print(f"competitions={competitions}")
        if seasons and competitions and year:
            #filter
            context['seasons'] = seasons
            context['competitions'] = competitions
            matchs = Match.objects.filter(competition_season__season__start_year = year,
                                           competition_season__competition__team_type__name=team_type
                                           )  
            if matchs:
                context['matchs'] = matchs
            else:
                context['matchs'] = None

        if seasons:
            context['seasons'] = seasons

        return context
    
class FixturesCompetitionsViews(TemplateView):
    template_name = "app_fixtures/fixtures.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        team_type = kwargs.get('team_type')
        year = kwargs.get('start_year')
        competitions_slug = kwargs.get('competitions_slug')
        context['selected_start_year'] = year
        context['selected_competitions'] = competitions_slug
        competitions = CompetitionSeason.objects.filter(competition__team_type__name=team_type, season__start_year=year).values_list('competition__id', 'competition__name', 'competition__slug', named=True)
        seasons = (
            CompetitionSeason.objects
            # .filter(competition__team_type__name=team_type)
            .values("season__name", "season__start_year")
            .distinct()
        )
        if team_type and year and competitions_slug:
            if competitions_slug != 'all-competitions':
                matchs = Match.objects.filter(
                    competition_season__competition__slug = competitions_slug,
                    competition_season__season__start_year = year,
                    competition_season__competition__team_type__name = team_type,
                    )
                context['matchs'] = matchs

            else:
                #match
                matchs = Match.objects.filter(
                    competition_season__season__start_year = year,
                    competition_season__competition__team_type__name = team_type
                    )
                context['matchs'] = matchs
                
            
            context['seasons'] = seasons
            context['competitions'] = competitions

        return context
    