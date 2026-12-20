from django import template
from django.templatetags.static import static

from ..models import Profile

register=template.Library()

@register.simple_tag
def avatar_url(user):
    if not user or not user.is_authenticated:
        return static('blogs/default-avatar.svg')
    profile=Profile.objects.filter(user=user).first()
    if profile and profile.avatar:
        return profile.avatar.url
    return static('blogs/default-avatar.svg')