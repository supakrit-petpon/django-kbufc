from django import forms
from django.core.exceptions import ValidationError
from .models import Match

class MatchForm(forms.ModelForm):
        
    def clean(self):
        cleaned_data = super().clean()
        errors = {}
        home_team = cleaned_data.get("home_team")
        away_team = cleaned_data.get("away_team")
        season = cleaned_data.get("competition_season")
        # Home vs Away ต้องไม่ซ้ำ
        if home_team == away_team:
            errors['away_team'] = ValidationError("Home and away teams cannot be the same.")
            errors['home_team'] = ValidationError("Home and away teams cannot be the same.")

        # ต้องอยู่ใน season เดียวกัน
        if (home_team.competition_season != season or away_team.competition_season != season) and (home_team.competition_season != away_team.competition_season):
            errors['away_team'] = ValidationError("Both teams must belong to the same season.")

        # ต้องเป็นประเภททีมเดียวกัน (ชาย/หญิง)
        if home_team.team.team_type != away_team.team.team_type:
            errors['away_team'] = ValidationError("Both teams must belong to the same gender.")

        if errors:
            raise ValidationError(errors)
