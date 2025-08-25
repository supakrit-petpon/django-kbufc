from django import forms
from django.core.exceptions import ValidationError

from app_competitions.models import CompetitionSeasonTeam

class CompetitionSeasonInlineFormset(forms.BaseInlineFormSet):
    def clean(self):
        cleaned_data = super().clean()

        competitions = []
        for form in self.forms:
            if form.cleaned_data.get('DELETE', False):
                continue
            competition = form.cleaned_data.get('competition')
            if competition in competitions:
                raise ValidationError("ไม่สามารถเลือก competition เดียวกันซ้ำได้")
            competitions.append(competition)
        return cleaned_data

class CompetitionSeasonTeamInlineFormset(forms.BaseInlineFormSet):
    def clean(self):
        cleaned_data = super().clean()

        competitions = []
        for form in self.forms:
            if form.cleaned_data.get('DELETE', False):
                continue
            team = form.cleaned_data.get('team')
            if team in competitions:
                raise ValidationError("ไม่สามารถเลือก team เดียวกันซ้ำได้")
            competitions.append(team)
        return cleaned_data

class CompetitionSeasonTeamForm(forms.ModelForm):
    class Meta:
        model = CompetitionSeasonTeam
        fields = ['team', 'is_active']
        labels = {
            'team': 'ทีม',
            'is_active': 'ยังอยู่ในลีก'
        }

    def clean(self):
        cleaned_data = super().clean()
        team = cleaned_data.get('team')
        competition = cleaned_data.get('competition_season')  # competition ของ season
        if team and competition:
            if team.team_type != competition.competition.gender:
                raise ValidationError(
                    f"{team} ไม่สามารถอยู่ในรายการแข่งขันนี้ได้ {competition.competition.name}"
                )
        return cleaned_data
    
class SeasonForm(forms.ModelForm):
    class Meta:
        fields = ['name', 'start_year', 'end_year']
        labels = {
            'name': 'ชื่อฤดูกาล',
            'start_year': 'ปีที่เรื่ม',
            'end_year': 'ปีที่สิ้นสุด',
        }