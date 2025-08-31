from django import forms

from app_teams.models import Player, Staff, Team, TeamType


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

        #cheak first_name last_name
        first_name = cleaned_data.get('first_name')
        last_name = cleaned_data.get('last_name')
        if first_name and last_name:
            exist_player_name = Player.objects.filter(
                first_name__iexact= first_name.strip(),
                last_name__iexact= last_name.strip()
            ).exclude(pk=self.instance.pk).first()

            if exist_player_name:
                self.add_error('first_name', forms.ValidationError('ไม่สามารถเพิ่มนักเตะที่มีชื่อและนามสกุลเดียวกันได้'))
                self.add_error('last_name', forms.ValidationError('ไม่สามารถเพิ่มนักเตะที่มีชื่อและนามสกุลเดียวกันได้'))

        #check player gender and team_type(men, woman, academy)
        gender = cleaned_data.get('gender')
        team = cleaned_data.get('team')
        if gender and team:
            team_type_gender = team.team_type.name
            if team_type_gender in ['men', 'woman']:
                if gender != team_type_gender:
                    self.add_error('gender', forms.ValidationError(f'ไม่สามารถอยู่ทีมนี้ได้ เนื่องจากเพศไม่ตรงกับประเภททีม'))
                    self.add_error('team', forms.ValidationError(f'ไม่สามารถอยู่ทีมนี้ได้ เนื่องจากเพศไม่ตรงกับประเภททีม'))

                #Check Shirt Number and is_stay and team
        shirt_numner = cleaned_data.get('shirt_number')
        if shirt_numner:
            exist_player_shirt_number = Player.objects.filter(
                shirt_numner__iexact = shirt_numner,
                is_stay=True,
                team=team
            ).exclude(pk=self.instance.pk).first()

            if exist_player_shirt_number:
                self.add_error('shirt_number', forms.ValidationError('นักเตะที่อยู่ในทีมเดียวกันที่ยังอยู่ในทีมไม่สามารถใส่เบอร์เดียวกันได้'))
                self.add_error('team', forms.ValidationError('นักเตะที่อยู่ในทีมเดียวกันที่ยังอยู่ในทีมไม่สามารถใส่เบอร์เดียวกันได้'))
            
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

        team_name = cleaned_data.get("name")
        team_type = cleaned_data.get("team_type")

        # ตรวจสอบว่าทั้งสองฟิลด์มีข้อมูลแล้วก่อนจะทำ validation
        if team_name and team_type:
            # ใช้ filter() และ exclude() เพื่อค้นหาทีมที่มีชื่อและประเภททีมซ้ำกัน
            # และต้องไม่ใช่ตัวมันเอง (กรณีแก้ไขข้อมูล)
            exist_team = Team.objects.filter(
                name__iexact=team_name, 
                team_type=team_type
            ).exclude(pk=self.instance.pk).first()

            if exist_team:
                # เพิ่มข้อผิดพลาดไปที่แต่ละฟิลด์โดยใช้ add_error()
                self.add_error(
                    'name', 
                    forms.ValidationError("ชื่อทีมนี้ถูกใช้ไปแล้ว")
                )
                self.add_error(
                    'team_type', 
                    forms.ValidationError("ชื่อทีมนี้และประเภททีมนี้ถูกใช้ไปแล้ว")
                )

        return cleaned_data
    
class TeamTypeForm(forms.ModelForm):
    class Meta:
        model = TeamType
        fields = ['name']
        labels = {'name': 'ชื่อประเภททีม'}

    def clean_name(self):
        # ใช้เมธอด clean_name() เพื่อตรวจสอบฟิลด์ 'name' โดยเฉพาะ
        name = self.cleaned_data.get('name')

        # ตรวจสอบว่ามี TeamType ที่มีชื่อนี้อยู่แล้วหรือไม่
        if TeamType.objects.filter(name__iexact=name).exists():
            raise forms.ValidationError("ชื่อประเภททีมนี้มีอยู่แล้ว")

        return name
