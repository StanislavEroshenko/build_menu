from django import template
from django.urls import resolve
from tree_menu.models import Menu, MenuItem
from tree_menu.utils import build_menu_tree

register = template.Library()


@register.inclusion_tag("tree_menu/menu.html", takes_context=True)
def draw_menu(context, menu_name):
    request = context["request"]

    current_path = request.path

    menu = Menu.objects.get(name=menu_name)
    items = list(MenuItem.objects.filter(menu=menu).select_related("parent"))

    active_id = None
    for i in items:
        if i.get_url() == current_path:
            active_id = i.id
            break

    tree = build_menu_tree(items, active_id)

    return {"tree": tree}