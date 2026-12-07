from django import template

register = template.Library()


@register.filter
def member_count(community):
    return community.members.count()