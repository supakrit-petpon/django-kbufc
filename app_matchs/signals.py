
import os
from django.db import models
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Match, MatchScore

# 🔹 ลบไฟล์เก่าเมื่อมีการเปลี่ยนรูป
@receiver(post_save, sender=Match)
def auto_delete_old_image_on_change(sender, instance, **kwargs):
    if not instance.pk:
        return  # ถ้าเป็น object ใหม่ ไม่ต้องทำอะไร

    try:
        old_image = Match.objects.get(pk=instance.pk).match_image
    except Match.DoesNotExist:
        return

    new_image = instance.match_image
    if old_image and old_image != new_image:  # มีการเปลี่ยนรูป
        if os.path.isfile(old_image.path):
            os.remove(old_image.path)

# 🔹 ลบไฟล์เมื่อ object ถูกลบ
@receiver(post_delete, sender=Match)
def auto_delete_image_on_delete(sender, instance, **kwargs):
    if instance.match_image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)

@receiver(post_save, sender=MatchScore)
def update_match_score(sender, instance, created, **kwargs):
    # Logic นี้จะทำงานเมื่อมีการสร้างหรืออัปเดต MatchScore
    match = instance.match
    recalculate_and_save_scores(match)

@receiver(post_delete, sender=MatchScore)
def delete_match_score(sender, instance, **kwargs):
    # Logic นี้จะทำงานเมื่อมีการลบ MatchScore
    match = instance.match
    recalculate_and_save_scores(match)

def recalculate_and_save_scores(match):
    # คำนวณคะแนนใหม่ทั้งหมดจาก MatchScore ทั้งหมดใน Match นั้น
    match_scores = MatchScore.objects.filter(match=match).values_list('player_score_id', 'opponent_player_name', 'is_own_goal', named=True)
    our_score = len([row.player_score_id for row in match_scores if (row.player_score_id is not None and row.is_own_goal == False) or (row.opponent_player_name is not None and row.is_own_goal == True)])
    opponent_score = len([row.opponent_player_name for row in match_scores if (row.opponent_player_name is not None and row.is_own_goal == False) or (row.player_score_id is not None and row.is_own_goal == True)])

    # Logic การอัปเดตคะแนนตามชื่อทีม
    if "KASEM" in match.home_team.team.name:
        home_score_new = our_score
        away_score_new = opponent_score
    else:
        home_score_new = opponent_score
        away_score_new = our_score
        
    # ตรวจสอบว่าคะแนนมีการเปลี่ยนแปลงหรือไม่ก่อนบันทึก
    if match.home_score != home_score_new or match.away_score != away_score_new:
        match.home_score = home_score_new
        match.away_score = away_score_new
        
        # สำคัญมาก! บันทึกการเปลี่ยนแปลงโดยระบุ fields ที่ต้องการอัปเดต
        match.save(update_fields=['home_score', 'away_score'])