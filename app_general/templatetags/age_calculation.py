from django import template
from datetime import datetime


register = template.Library()

@register.filter
def age_calculation(value):
    """
    Calulation age with date of birth
    """
    if not value:
        return ""
    
    date_of_birth_year = int(value)
    current_date = datetime.today()
    current_year = int(current_date.year)
    age = current_year - date_of_birth_year

    return f"{age}"
