from django import template
from django.conf import settings
from django.utils.safestring import mark_safe

from ..widgets import render_widget

register = template.Library()


def _ref():
    return getattr(settings, "FACESEEK_REF", "YOURCODE")


@register.simple_tag
def face_search_widget():
    return mark_safe(render_widget("face", _ref()))


@register.simple_tag
def ai_detector_widget():
    return mark_safe(render_widget("ai", _ref()))
