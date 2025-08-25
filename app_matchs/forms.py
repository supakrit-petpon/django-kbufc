from django import forms
from django.core.exceptions import ValidationError
from collections import Counter

from app_matchs.models import MatchDiscipline, MatchSubstitution
from app_teams.models import Player

def check_season_team_type(match, form):
    if not match or not getattr(match, "pk", None):
        return  # match ยังไม่ได้ save
    season_team_type = match.competition_season.competition.gender
    
    if form.cleaned_data.get('player') is not None:
        if form.cleaned_data.get('player').gender != season_team_type:
            form.add_error("player", "ไม่สามารถเพิ่มนักเตะคนนี้ได้ เพราะเพศของนักเตะไม่ตรงกับรายการแข่งขัน")


    # if (form.cleaned_data.get('player_score') is not None and form.cleaned_data.get('minutes') is not None):
    #     player_score = form.cleaned_data.get('player_score')
    #     player_assist = form.cleaned_data.get('player_assist')
    #     if (player_score.gender != season_team_type) or (player_assist.gender != season_team_type):
    #         form.add_error("player_score", "ไม่สามารถเพิ่มนักเตะคนนี้ได้ เพราะเพศของนักเตะไม่ตรงกับรายการแข่งขัน")
    #         form.add_error("player_assist", "ไม่สามารถเพิ่มนักเตะคนนี้ได้ เพราะเพศของนักเตะไม่ตรงกับรายการแข่งขัน")

    # if (form.cleaned_data.get('player_score') is not None and form.cleaned_data.get('player_assist') is not None \
    #     and form.cleaned_data.get('minutes') is not None):
    #     player_score = form.cleaned_data.get('player_score')
    #     player_assist = form.cleaned_data.get('player_assist')
    #     if (player_score.gender != season_team_type) or (player_assist.gender != season_team_type):
    #         form.add_error("player_score", "ไม่สามารถเพิ่มนักเตะคนนี้ได้ เพราะเพศของนักเตะไม่ตรงกับรายการแข่งขัน")
    #         form.add_error("player_assist", "ไม่สามารถเพิ่มนักเตะคนนี้ได้ เพราะเพศของนักเตะไม่ตรงกับรายการแข่งขัน")

def check_subbed_out_or_subbed_in(match, *players, minutes, form, error_message, form_fields):
    if not match or not getattr(match, "pk", None):
        return  # match ยังไม่ได้ save

    if minutes is None:
        return  # ไม่มีเวลาที่จะเช็ค
    
    check_minutes(minutes, form)

    qs_subs = MatchSubstitution.objects.filter(match_id=match.id).values_list(
        "player_in", "player_out", "minutes", named=True
    )
    players = [player for player in players if player is not None]
    for row in qs_subs:
        subbed_player_in = row.player_in
        subbed_player_out = row.player_out
        subbed_minutes = row.minutes

        if subbed_minutes is None:
            continue  # ข้าม record ที่ไม่มี minutes

        for i, player in enumerate(players):
            if not getattr(player, "pk", None):
                continue  # player ยังไม่ได้ save

            if player.id == subbed_player_out and minutes > subbed_minutes:
                form.add_error(form_fields[i], error_message["subbed_out"])
            if player.id == subbed_player_in and minutes < subbed_minutes:
                form.add_error(form_fields[i], error_message["subbed_in"])

def check_minutes(minutes, form):
    if minutes is not None and (minutes <= 0 or minutes > 120):
        form.add_error("minutes", "นาทีต้องอยู่ระหว่าง 1-120 เท่านั้น")

class MatchForm(forms.ModelForm):
    def clean(self):
        cleaned_data = super().clean()
        errors = {}
        home_team = cleaned_data.get("home_team")
        away_team = cleaned_data.get("away_team")
        season = cleaned_data.get("competition_season")
        print(self.cleaned_data)
        if home_team and away_team and season:
            # Home vs Away ต้องไม่ซ้ำ
            if home_team == away_team:
                errors['home_team'] = ValidationError("ทีมเหย้าไม่สามารถเป็นทีมเดียวกันกับทีมเยือนได้")
                errors['away_team'] = ValidationError("ทีมเหย้าไม่สามารถเป็นทีมเดียวกันกับทีมเยือนได้")

            # ต้องอยู่ใน season เดียวกัน
            if (home_team.competition_season != season or away_team.competition_season != season) and (home_team.competition_season != away_team.competition_season):
                raise ValidationError("ทั้งสองทีมต้องอยู่ในการแข่งขันรายการเดียวกัน")


            if home_team.competition_season != season:
                errors['home_team'] = ValidationError("ทีมเหย้าไม่ได้อยู่ในรายการแข่งขันนี้")
                errors['competition_season'] = ValidationError("ทีมเหย้าหรือทีมเยือนไม่ได้อยู่ในรายการแข่งขันนี้")

            if away_team.competition_season != season:
                errors['away_team'] = ValidationError("ทีมเยือนไม่ได้อยู่ในรายการแข่งขันนี้")
                errors['competition_season'] = ValidationError("ทีมเหย้าหรือทีมเยือนไม่ได้อยู่ในรายการแข่งขันนี้")

            # ต้องเป็นประเภททีมเดียวกัน (ชาย/หญิง)
            if home_team.team.team_type != away_team.team.team_type:
                errors['home_team'] = ValidationError("ทั้งสองทีมต้องอยู่ในประเภททีมเดียวกัน (MEN vs MEN) หรือ (WOMAN vs WOMAN)")
                errors['away_team'] = ValidationError("ทั้งสองทีมต้องอยู่ในประเภททีมเดียวกัน (MEN vs MEN) หรือ (WOMAN vs WOMAN)")

            if errors:
                raise ValidationError(errors)
        
        return cleaned_data
    
    class Meta:
        fields = ['competition_season', 'home_team', 'away_team', 'match_datetime', 'match_status', 'stadium', 'home_pen_score', 'away_pen_score']
        labels = {
            'competition_season': 'ชื่อรายการแข่งขัน',
            'home_team': 'ทีมเหย้า',
            'away_team': 'ทีมเยือน',
            'match_datetime': 'วันเวลาที่แข่งขัน',
            'match_status': 'สถานะของแมตช์การแข่งขัน',
            'stadium': 'สนามแข่ง',
            'home_pen_score': 'สกอร์ของการยิงจุดโทษทีมเหย้า',
            'away_pen_score': 'สกอร์ของการยิงจุดโทษทีมเยือน',
        }
class MatchSubsitutionForm(forms.ModelForm):
    class Meta:
        fields = ['player_in', 'player_out', 'minutes', 'extra_time']
        labels = {
            'player_in': 'ผู้เล่นเข้า', 
            'player_out': 'ผู้เล่นออก', 
            'minutes': 'นาที', 
            'extra_time': 'ทดเวลาพิเศษ',
        }

class MatchLineUpForm(forms.ModelForm):
    class Meta:
        fields = ['player', 'is_captain', 'is_starting']
        labels = {
            'player': 'นักเตะ', 
            'is_captain': 'กัปตันทีม', 
            'is_starting': 'ตัวจริง'
        }

class MatchDisciplineForm(forms.ModelForm):
    class Meta:
        fields = ['player', 'discipline_type', 'minutes', 'extra_time']
        labels = {
            'player': 'นักเตะ', 
            'discipline_type': 'ประเภทของการคาดโทษ', 
            'minutes': 'นาที', 
            'extra_time': 'ทดเวลาพิเศษ',
        }

class MatchScoreForm(forms.ModelForm):
    class Meta:
        fields = ['player_score', 'player_assist', 'minutes', 'extra_time', 'opponent_player_name']
        labels = {
            'player_score': 'นักเตะที่ทำประตู', 
            'player_assist': 'นักเตะที่แอสซิส', 
            'minutes': 'นาที', 
            'extra_time': 'ทดเวลาพิเศษ',
            'opponent_player_name': 'ชื่อนักเตะทีมตรงข้าม'
        }

class MatchLineupInlineFormset(forms.BaseInlineFormSet):
    def clean(self):
        def common_validation(forms, players, match):
            for form in forms:
                check_season_team_type(match, form)

            is_starting_list = [form.cleaned_data.get("is_starting") for form in forms]
            if is_starting_list.count(True) > 11 or is_starting_list.count(True) < 11:
                raise ValidationError(f"นักเตะตัวจริงต้องมีเท่ากับ 11 คน, ตอนนี้มี {is_starting_list.count(True)} คน")
                    
            has_captain = [form.cleaned_data.get("is_captain") for form in forms if form is not None]      
            if has_captain.count(True)> 1 or has_captain.count(True) < 1:
                raise ValidationError(f"กัปตันทีมมีได้ 1 คน, ตอนนี้มี {has_captain.count(True)} คน")       
                    
            has_goalkeeper = [player for player in players if player.position == 'goalkeepers']
            if len(has_goalkeeper) > 1:
                raise ValidationError("ไม่สามารถมีผู้รักษาประตูมากกว่า 1 คน")
            if len(has_goalkeeper) < 1:
                raise ValidationError("ต้องส่งผู้รักษาประตูลงเล่น 1 คน")
                        
            duplicates_player = [item for item, count in Counter(players).items() if count > 1]
            if duplicates_player:
                raise ValidationError(f"ไม่สามารถเพิ่มนักเตะที่ลงแล้วได้: {[''.join(player.first_name) for player in duplicates_player]}")
                        
            shirt_num = [player.shirt_number for player in players]
            duplicated_shirt_num = [item for item, count in Counter(shirt_num).items() if count > 1]
            if duplicated_shirt_num:
                raise ValidationError(f"ไม่สามารถเพิ่มนักเตะที่มีเบอร์เดียวกันได้: {[''.join(number) for number in duplicated_shirt_num]}") 
        cleaned_data = super().clean()
        match = getattr(self.instance, "match", None) or self.instance
        if not match:
            return
        if match.match_status == "ns":
            players = [form.cleaned_data.get("player") for form in self.forms if form.cleaned_data.get("player") is not None]
            if players:
                common_validation(self.forms, players, match)

        if match.match_status != "ns":
            players = [form.cleaned_data.get("player") for form in self.forms if form.cleaned_data.get("player") is not None]
            if players:
               common_validation(self.forms, players, match)
            else:
                raise ValidationError("ต้องเพิ่มนักเตะเพราะว่า สถานะแมตช์ไม่ใช่ 'การแข่งขันยังไม่เริ่ม'")
        return cleaned_data

class MatchDisciplineFormset(forms.BaseInlineFormSet):
    def clean(self):
        cleaned_data =  super().clean()
        match = getattr(self.instance, "match", None) or self.instance
        if not match:
            return
        if match.match_status != "ns":
            for form in self.forms:
                if not form.cleaned_data.get("id") and not form.cleaned_data.get("DELETE", False):
                    player = form.cleaned_data.get("player")
                    minutes = form.cleaned_data.get("minutes")
                    discipline_type = form.cleaned_data.get("discipline_type")
                    check_minutes(minutes, form)
                    if player and minutes and discipline_type:
                        #ตรวจสอบการเพิ่มนักเตะที่ตรงเพศกับรายการที่แข่ง
                        check_season_team_type(match, form)
                        # qs_discipline_player = (MatchDiscipline.objects.filter(match=match, player=player).values_list("discipline_type", named=True))
                        # for row, count in Counter(qs_discipline_player).items():
                        #     if row[0] == 'yellow' and count >= 2:
                        #         form.add_error('player', 'ไม่สามารถคาดโทษนักเตะที่มีใบเหลือง 2 ใบได้')
                        #     if row[0] == 'red' and count == 1:
                        #         form.add_error('player', 'ไม่สามารถคาดโทษนักเตะที่โดนใบแดงแล้วได้')
                        
                    else:
                        form.add_error('player', 'กรุณาใส่ข้อมูลนักเตะ')
                        form.add_error('minutes', 'กรุณาใส่ข้อมูลนาที')
            
            exist_form = [
                {
                    "player": form.cleaned_data.get("player"),
                    "card": form.cleaned_data.get("discipline_type"),
                    "minutes": form.cleaned_data.get("minutes"),
                }
                for form in self.forms
                if form is not None and not form.cleaned_data.get("DELETE", False)
            ]
            card_counts = Counter((d["player"], d["card"]) for d in exist_form)
            minute_counts = Counter((d["player"], d["card"], d["minutes"]) for d in exist_form)

            # ✅ ตรวจสอบเงื่อนไข
            for (player, card), count in card_counts.items():
                if card == "yellow" and count > 2:
                    raise ValidationError(f"{player} ไม่สามารถโดนใบเหลืองเกิน 2 ใบได้")
                if card == "red" and count > 1:
                    raise ValidationError(f"{player} ไม่สามารถโดนใบแดงเกิน 1 ใบได้")
                if (card == "yellow" and count > 2) and (card == "red" and count > 1):
                    print()
            for (player, card, minutes), count in minute_counts.items():
                if count > 1:
                    raise ValidationError(f"{player} ไม่สามารถโดน {card} ซ้ำกันในนาทีที่ {minutes} ได้")

            # ✅ ตรวจสอบใบเหลือง + ใบแดงพร้อมกันในนาทีเดียวกัน
            same_minute = Counter((d["player"], d["minutes"]) for d in exist_form)
            for (player, minutes), count in same_minute.items():
                cards_in_minute = {d["card"] for d in exist_form if d["player"] == player and d["minutes"] == minutes}
                if "yellow" in cards_in_minute and "red" in cards_in_minute:
                    raise ValidationError(f"{player} ไม่สามารถโดนใบเหลืองและใบแดงพร้อมกันในนาทีที่ {minutes} ได้")
            # ✅ เพิ่มเงื่อนไขใหม่: ถ้ามีเหลืองอยู่แล้ว 2 → ห้ามได้แดงเพิ่ม
            for player in {d["player"] for d in exist_form}:
                yellow_count = card_counts.get((player, "yellow"), 0)
                red_count = card_counts.get((player, "red"), 0)
                if yellow_count >= 2 and red_count > 0:
                    raise ValidationError(f"{player} มีใบเหลืองครบ 2 ใบแล้ว ไม่สามารถโดนใบแดงได้")
        
        #ถ้าแมตช์ยังไม่เริ่มแต่ เพิ่มการคาดโทษ
        elif match.match_status == "ns" and self.forms != []:
            raise ValidationError("แมตช์การแข่งขันยังไม่เริ่ม ไม่สามารถเพิ่มการคาดโทษได้")
        
        return cleaned_data

class MatchScoreFormset(forms.BaseInlineFormSet):
    def clean(self):
        cleaned_data = super().clean()
        match = getattr(self.instance, "match", None) or self.instance
        if not match:
            return
        if match.match_status != "ns":
            for form in self.forms:
                if not form.cleaned_data.get("id") and not form.cleaned_data.get("DELETE", False):
                    player_score = form.cleaned_data.get("player_score")
                    player_assist = form.cleaned_data.get("player_assist")
                    minutes = form.cleaned_data.get("minutes")
                    opponent_player_name = form.cleaned_data.get("opponent_player_name")

                    if not player_score and not player_assist and not opponent_player_name:
                        form.add_error('player_score', 'กรุณาใส่ข้อมูลนักเตะ')
                        form.add_error('player_assist', 'กรุณาใส่ข้อมูลนักเตะ')
                        form.add_error('opponent_player_name', 'กรุณาใส่ข้อมูลนักเตะ')

                    if not player_score and player_assist and minutes:
                        form.add_error('player_score', 'ไม่สามารถแอสซิสโดยไม่มีผู้ที่ทำประตูได้')

                    if player_score and minutes:
                        if player_score == player_assist:
                            form.add_error('player_score', 'นักเตะที่ทำประตูไม่สามารถเป็นคนเดียวกับนักเตะที่แอสซิสได้')
                            form.add_error('player_assist', 'นักเตะที่ทำประตูไม่สามารถเป็นคนเดียวกับนักเตะที่แอสซิสได้')
                        if opponent_player_name:
                            form.add_error('opponent_player_name', 'การทำประตูของทีมเรา ไม่ต้องใส่ชื่อทีมฝ่ายตรงข้าม')

                        check_season_team_type(match, form)
                        check_subbed_out_or_subbed_in(match, player_score, player_assist,
                                                    minutes=minutes, form=form, error_message={
                                                        'subbed_out': 'นักเตะที่ถูกเปลี่ยนตัวออกแล้วไม่สามารถยิงประตูหรือแอสซิสได้',
                                                        'subbed_in': 'นักเตะไม่สามารถยิงประตูหรือแอสซิสก่อนที่จะถูกส่งลงสนามได้',   
                                                        }, form_fields=['player_score', 'player_assist'])
        #ถ้าแมตช์ยังไม่เริ่มแต่ เพิ่มการการทำประตู
        elif match.match_status == "ns" and self.forms != []:
            raise ValidationError("แมตช์การแข่งขันยังไม่เริ่ม ไม่สามารถเพิ่มการทำประตูได้")
        return cleaned_data

class MatchSubsitutionFormset(forms.BaseInlineFormSet):
    def clean(self):
        cleaned_data = super().clean()
        match = getattr(self.instance, "match", None) or self.instance
        if not match:
            return
        if match.match_status != "ns":
            for form in self.forms:
                #เช็ค record ล่าสุดที่เพิ่ม
                if not form.cleaned_data.get("id") and not form.cleaned_data.get("DELETE", False):
                    current_player_in = form.cleaned_data.get("player_in")
                    current_player_out = form.cleaned_data.get("player_out")
                    minutes = form.cleaned_data.get("minutes")
                    #ตรวจสอบการเพิ่มนักเตะที่ตรงเพศกับรายการที่แข่ง
                    check_season_team_type(match, form)
                    #ถ้าไม่ใส่ข้อมูลนักเตะ
                    if (current_player_in is None and current_player_out is None) and not form.cleaned_data.get("DELETE", False):
                        form.add_error("player_in", "กรูณาใส่ข้อมูลนักเตะ")
                        form.add_error("player_out", "กรูณาใส่ข้อมูลนักเตะ")
                        form.add_error("minutes", "กรูณาใส่นาที")

                    check_minutes(minutes, form)
                    #ถ้านักเตะเข้าและออกเป็นคนเดียวกัน
                    if current_player_in == current_player_out and (current_player_in is not  None and current_player_out is not None):
                        form.add_error("player_in", "นักเตะที่เปลี่ยนเข้า-ออกไม่สามารถเป็นคนเดียวกันได้")
                        form.add_error("player_out", "นักเตะที่เปลี่ยนออก-เข้าไม่สามารถเป็นคนเดียวกันได้")

                    #ถ้าเปลี่ยนตัวผู้เล่นที่เคยเปลี่ยนไปแล้ว
                    subbed_out_list = MatchSubstitution.objects.filter(match_id=match.id).values_list('player_out', flat=True)
                    subbed_out_players = Player.objects.filter(id__in=subbed_out_list)
                    if current_player_out in subbed_out_players and (current_player_in is not  None and current_player_out is not None):
                        form.add_error("player_out", "นักเตะคนนี้โดนเปลี่ยนตัวออกไปแล้ว")

                    #ถ้าเปลี่ยนตัวผู้เล่นที่อยู่ในสนามอยู่แล้ว
                    subbed_in_list = MatchSubstitution.objects.filter(match_id=match.id).values_list('player_in', flat=True)
                    subbed_in_players = Player.objects.filter(id__in=subbed_in_list)
                    if current_player_in in subbed_in_players and (current_player_in is not  None and current_player_out is not None):
                        form.add_error("player_in", "นักเตะคนนี้อยู่ในสนามอยู่แล้ว")     
        elif match.match_status == "ns" and self.forms != []:
            raise ValidationError("แมตช์การแข่งขันยังไม่เริ่ม ไม่สามารถเปลี่ยนตัวผู้เล่นได้")
        return cleaned_data
