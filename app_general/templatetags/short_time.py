from django import template
from django.utils.timesince import timesince
from django.utils import timezone

register = template.Library()

@register.filter
def short_timesince(value):
    """
    Convert datetime to short format like '4 h', '3 d', '15 m'
    """
    if not value:
        return ""
    
    now = timezone.now()
    ts = timesince(value, now)  # e.g. '4 hours, 20 minutes'
    first_part = ts.split(",")[0]  # '4 hours'
    num, unit = first_part.split()[:2]  # ['4', 'hours']

    # shorten unit
    short_unit = unit[0]  # 'h' from 'hours'
    return f"{num} {short_unit}"
