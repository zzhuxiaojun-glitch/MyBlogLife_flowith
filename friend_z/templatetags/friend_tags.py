from django import template

register = template.Library()

STAT_SLOTS = [
    "HP","MP","ATK","DEF",
    "POWER","AGILITY","INTELLIGENCE","CHARM",
    "Luck","CRIT","STA","RES",
]


STAT_META = {
    "HP":   {"icon":"❤", "label":"HP·生命",   "desc":"生命值，决定生存能力"},
    "MP":   {"icon":"✦", "label":"MP·法力",   "desc":"魔力值，用于技能"},
    "ATK":  {"icon":"⚔", "label":"ATK·攻击",  "desc":"攻击力"},
    "DEF":  {"icon":"🛡", "label":"DEF·防御",  "desc":"防御力"},

    "POWER": {"icon":"⚔️", "label":"POWER·力量", "desc":"力量，影响近战输出/负重"},
    "AGILITY":{"icon":"🏃", "label":"AGILITY·敏捷","desc":"敏捷，影响闪避/行动顺序"},
    "INTELLIGENCE":{"icon":"🧠","label":"INTELLIGENCE·智慧","desc":"智力，影响策略/法术效率"},
    "CHARM":{"icon":"✨", "label":"CHARM·魅力","desc":"魅力，影响社交/好感"},

    "Luck": {"icon":"🍀", "label":"Luck·幸运", "desc":"幸运，影响掉落/暴击等随机事件"},
    "CRIT": {"icon":"✸", "label":"CRIT·暴击", "desc":"暴击率/暴击倾向"},
    "STA": {"icon":"⚡", "label":"STA·耐力", "desc":"STAMINA耐力，影响持续行动能力"},
    "RES":  {"icon":"⛨", "label":"RES·抗性",  "desc":"抗性，影响异常状态/元素减伤"},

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



from django import template
register = template.Library()

@register.simple_tag
def stat_slots():
    return STAT_SLOTS

# ✅ 改成 filter：返回一个 dict，模板再用 .xxx 或 dict_get 取字段
@register.filter
def stat_meta(key):
    return STAT_META.get(key, {})

@register.filter
def dict_get(d, k):
    if isinstance(d, dict):
        return d.get(k, "")
    return ""



