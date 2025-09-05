import os
from django.db import models
from django.db.models.signals import pre_save, post_delete
from django.dispatch import receiver

from .models import News, Player, Staff, Team

# 🔹 ลบไฟล์เก่าเมื่อมีการเปลี่ยนรูป
@receiver(pre_save, sender=Player)
def player_auto_delete_old_image_on_change(sender, instance, **kwargs):
    if not instance.pk:
        return  # ถ้าเป็น object ใหม่ ไม่ต้องทำอะไร

    try:
        old_image = Player.objects.get(pk=instance.pk).image
    except Player.DoesNotExist:
        return

    new_image = instance.image
    if old_image and old_image != new_image:  # มีการเปลี่ยนรูป
        if os.path.isfile(old_image.path):
            os.remove(old_image.path)

@receiver(pre_save, sender=Staff)
def staff_auto_delete_old_image_on_change(sender, instance, **kwargs):
    if not instance.pk:
        return  # ถ้าเป็น object ใหม่ ไม่ต้องทำอะไร

    try:
        old_image = Staff.objects.get(pk=instance.pk).image
    except Staff.DoesNotExist:
        return

    new_image = instance.image
    if old_image and old_image != new_image:  # มีการเปลี่ยนรูป
        if os.path.isfile(old_image.path):
            os.remove(old_image.path)

@receiver(pre_save, sender=Team)
def team_auto_delete_old_image_on_change(sender, instance, **kwargs):
    if not instance.pk:
        return  # ถ้าเป็น object ใหม่ ไม่ต้องทำอะไร

    try:
        old_image = Team.objects.get(pk=instance.pk).image
    except Team.DoesNotExist:
        return

    new_image = instance.image
    if old_image and old_image != new_image:  # มีการเปลี่ยนรูป
        if os.path.isfile(old_image.path):
            os.remove(old_image.path)

# 🔹 ลบไฟล์เมื่อ object ถูกลบ
@receiver(post_delete, sender=Player)
def player_auto_delete_image_on_delete(sender, instance, **kwargs):
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)

@receiver(post_delete, sender=Staff)
def staff_auto_delete_image_on_delete(sender, instance, **kwargs):
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)           

@receiver(post_delete, sender=Team)
def team_auto_delete_image_on_delete(sender, instance, **kwargs):
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)           
