from django import template

register = template.Library()

STAT_META = {
    "POWER":  {"icon": "⚔️", "label": "POWER"},
    "AGILITY":  {"icon": "🏃", "label": "AGILITY"},
    "INTELLIGENCE":  {"icon": "🧠", "label": "INTELLIGENCE"},
    "CHARM":  {"icon": "✨", "label": "CHARM"},

    "HP":  {"icon": "❤", "label": "HP"},
    "MP":  {"icon": "✦", "label": "MP"},
    "ATK": {"icon": "⚔", "label": "ATK"},
    "DEF": {"icon": "🛡", "label": "DEF"},
    "AGI": {"icon": "🪽", "label": "AGI"},
    "INT": {"icon": "📘", "label": "INT"},
    "Luck":{"icon": "🍀", "label": "Luck"},
}

@register.filter
def dict_get(d, key):
    if isinstance(d, dict):
        return d.get(key)
    return None

@register.simple_tag
def stat_icon(key):
    return STAT_META.get(key, {"icon": "◆"}).get("icon", "◆")

@register.simple_tag
def stat_label(key):
    return STAT_META.get(key, {"label": key}).get("label", key)
