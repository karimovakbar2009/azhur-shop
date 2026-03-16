from multiprocessing.reduction import register

from AZHUR.models import Category
from django import template

register = template.Library()

@register.simple_tag()
def get_categories():
    cats = Category.objects.all()
    return cats

