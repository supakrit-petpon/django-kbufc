from django import forms
from django.core.exceptions import ValidationError

from app_competitions.models import Competition, CompetitionSeasonTeam, Season


class CompetitionSeasonTeamInlineFormset(forms.BaseInlineFormSet):
    def clean(self):
        cleaned_data = super().clean()

        if any(self.errors):
            return
        
        competitions_season_team = []
        for form in self.forms:
            if form.cleaned_data.get('DELETE', False):
                continue
            team = form.cleaned_data.get('team')
            if team in competitions_season_team:
                form.add_error('team', 'ไม่สามารถเลือกทีมซ้ำได้')
                
            competitions_season_team.append(team)

        # 2. ตรวจสอบประเภททีม
        competition_instance = None
        # หากอยู่หน้า 'แก้ไข' (change page)
        if self.instance.pk:
            competition_instance = self.instance.competition
        # หากอยู่หน้า 'เพิ่ม' (add page)
        else:
            # ดึง ID ของ competition จากข้อมูลฟอร์มหลัก
            competition_id = self.data.get('competition')
            if competition_id:
                try:
                    competition_instance = Competition.objects.get(pk=competition_id)
                except Competition.DoesNotExist:
                    pass
        
        if competition_instance:
            competition_team_type = competition_instance.team_type
            for form in self.forms:
                if form.cleaned_data.get('DELETE', False):
                    continue
                team = form.cleaned_data.get('team')
                if team and team.team_type != competition_team_type:
                    form.add_error(
                        'team', 
                        f'{team} ไม่สามารถอยู่ในรายการ {competition_instance.name} ได้ เพราะเป็นคนละประเภททีมกัน'
                    )
        
        return cleaned_data

class CompetitionSeasonTeamForm(forms.ModelForm):
    class Meta:
        model = CompetitionSeasonTeam
        fields = ['team', 'is_active']
        labels = {
            'team': 'ทีม',
            'is_active': 'ยังอยู่ในลีก'
        }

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
        
class SeasonForm(forms.ModelForm):
    class Meta:
        fields = ['name', 'start_year', 'end_year']
        labels = {
            'name': 'ชื่อฤดูกาล',
            'start_year': 'ปีที่เรื่ม',
            'end_year': 'ปีที่สิ้นสุด',
        }

    def clean(self):
        cleaned_data = super().clean()

        season_name = cleaned_data.get('name')
        if season_name:
            exist_season_name = Season.objects.filter(
                name__iexact= season_name.strip()
            ).exclude(pk=self.instance.pk).first()
            if exist_season_name:
                self.add_error('name', forms.ValidationError('ไม่สามารถเพิ่มฤดูกาลซ้ำได้'))
        
        start_year = cleaned_data.get('start_year')
        end_year = cleaned_data.get('end_year')
        if start_year and end_year:
            exist_start_end_year = Season.objects.filter(
                start_year = start_year,
                end_year = end_year
            ).exclude(pk=self.instance.pk).first()
            if exist_start_end_year:
                self.add_error('start_year', forms.ValidationError('ไม่สามารถเพิ่มปีที่เริ่มซ้ำได้'))
                self.add_error('end_year', forms.ValidationError('ไม่สามารถเพิ่มปีที่สิ้นสุดซ้ำได้'))

class CompetitionForm(forms.ModelForm):

    class Meta:
        model = Competition
        fields = ['name', 'logo_image', 'team_type']
        labels = {
            'name': 'ชื่อรายการแข่งขัน',
            'logo_image': 'โลโก้ของรายการแข่งขัน',
            'team_type': 'ประเภททีม',
        }

    def clean(self):
        cleaned_data =  super().clean()

        comp_name = cleaned_data.get('name')
        team_type = cleaned_data.get('team_type')

        if comp_name and team_type:
            exist_comp_team_type = Competition.objects.filter(
                name__iexact = comp_name.strip(),
                team_type=team_type
            ).exclude(pk=self.instance.pk).first()
            if exist_comp_team_type:
                self.add_error('name', forms.ValidationError('ไม่สามารถเพิ่มรายการแข่งขันซ้ำได้'))
                self.add_error('team_type', forms.ValidationError('ไม่สามารถเพิ่มรายการแข่งขันซ้ำได้'))

        return cleaned_data