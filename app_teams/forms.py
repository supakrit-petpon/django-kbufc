from django import forms
from django.core.exceptions import ValidationError

from app_teams.models import Player, Staff, Team


class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['first_name', 'last_name', 'nationality', 'gender', 'position', 'shirt_number', 'date_of_birth',
                  'personal_info', 'profile_image', 'details_image1', 'details_image2', 'is_stay', 'team']
        labels = {
            'first_name': 'ชื่อ',
            'last_name': 'นามสกุล',
            'nationality': 'สัญชาติ',
            'gender': 'เพศ',
            'position': 'ตำแหน่ง',
            'shirt_number': 'หมายเลขเสื้อ',
            'date_of_birth': 'วัน/เดือน/ปีเกิด',
            'personal_info': 'ประวัติส่วนตัว',
            'profile_image': 'รูปโปรไฟล์(แสดงในหน้าแมตช์แข่่งขัน)',
            'details_image1': 'รูปที่ 1(แสดงในหน้าข้อมูลนักเตะ)',
            'details_image2': 'รูปที่ 2(แสดงในหน้าข้อมูลนักเตะ)',
            'is_stay': 'ยังอยู่กับทีม',
            'team': 'ทีม'
        }

    def clean(self):
        cleaned_data = super().clean()
        player_gender = cleaned_data.get('gender')
        team = cleaned_data.get('team')
        if player_gender and team:
            if player_gender != team.team_type:
                self.add_error("team", f"Team '{team}' ต้องเป็นเพศ {player_gender} เท่านั้น")
        return cleaned_data
    
class StaffForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['first_name', 'last_name', 'nationality', 'gender', 'position', 'date_of_birth',
                  'personal_info', 'profile_image', 'details_image1', 'details_image2', 'is_stay', 'team']
        labels = {
            'first_name': 'ชื่อ',
            'last_name': 'นามสกุล',
            'nationality': 'สัญชาติ',
            'gender': 'เพศ',
            'position': 'ตำแหน่ง',
            'date_of_birth': 'วัน/เดือน/ปีเกิด',
            'personal_info': 'ประวัติส่วนตัว',
            'profile_image': 'รูปโปรไฟล์(แสดงในหน้าแมตช์แข่่งขัน)',
            'details_image1': 'รูปที่ 1(แสดงในหน้าข้อมูลสต๊าฟ)',
            'details_image2': 'รูปที่ 2(แสดงในหน้าข้อมูลสต๊าฟ)',
            'is_stay': 'ยังอยู่กับทีม',
            'team': 'ทีม'
        }

class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'logo_image', 'acronym', 'team_type']
        labels = {
            'name': 'ชื่อ',
            'logo_image': 'รูปโลโก้ทีม',
            'acronym': 'ชื่อย่อของทีม',
            'team_type': 'ประเภททีม'
        }
    def clean(self):
        cleaned_data = super().clean()
        errors = {}
        team_name = cleaned_data.get("name")
        team_type = cleaned_data.get("team_type")

        if team_name and team_type:
            exist_team = Team.objects.filter(
                name=team_name, 
                team_type=team_type
            ).exclude(pk=self.instance.pk).first()  
            # exclude pk ของตัวเองออกไป จะได้ไม่ตรวจเจอ record ตัวเดิม

            if exist_team:
                errors['name'] = forms.ValidationError("ชื่อนี้ถูกใช้ไปแล้ว")
                errors['team_type'] = forms.ValidationError("ชื่อทีมนี้และประเภททีมนี้ถูกใช้ไปแล้ว")

        if errors:
            raise forms.ValidationError(errors)

        return cleaned_data
