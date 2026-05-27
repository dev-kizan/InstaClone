import datetime
from django import template
from django.utils import timezone

register = template.Library()

@register.filter
def time_since_custom(value):
    now = timezone.now()

    if not isinstance(value, datetime.datetime):
        return value

    diff = now - value

    seconds = diff.total_seconds()
    minutes = seconds // 60
    hours = minutes // 60
    days = diff.days
    weeks = days // 7

    if seconds < 60:
        return "a while ago"
    elif minutes < 60:
        return f"{int(minutes)}m"
    elif hours < 24:
        return f"{int(hours)}h"
    elif days == 1:
        return "1d"
    elif days < 7:
        return f"{int(days)}d"
    else:
        return f"{int(weeks)}w"
