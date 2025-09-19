
import os
from django.db import models
from django.db.models.signals import pre_save ,post_delete
from django.dispatch import receiver

from app_general.models import Sponsor



# 🔹 ลบไฟล์เก่าเมื่อมีการเปลี่ยนรูป
@receiver(pre_save, sender=Sponsor)
def auto_delete_old_image_on_change(sender, instance, **kwargs):
    if not instance.pk:
        return  # ถ้าเป็น object ใหม่ ไม่ต้องทำอะไร

    try:
        old_image = Sponsor.objects.get(pk=instance.pk).match_image
    except Sponsor.DoesNotExist:
        return

    new_image = instance.image
    if old_image and old_image != new_image:  # มีการเปลี่ยนรูป
        if os.path.isfile(old_image.path):
            os.remove(old_image.path)

# 🔹 ลบไฟล์เมื่อ object ถูกลบ
@receiver(post_delete, sender=Sponsor)
def auto_delete_image_on_delete(sender, instance, **kwargs):
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)
