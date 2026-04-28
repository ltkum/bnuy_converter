DEFAULTS_GENERIC = {
    "hints": "on",
    "goal": "ganon",
    "item_placement": "advanced",
    "accessibility": "items",
    "spoilers": "on",
    "weapons": "randomized",
    "dungeon_items": "standard"
}

DEFAULT_CRYSTAL_HANDLING = {
    "ganon": "7",
    "tower": "7",
}

DEFAULT_ENEMIZER_HANDLING = {
    "boss_shuffle": "none",
    "enemy_shuffle": "none",
    "enemy_damage": "default",
    "enemy_health": "default",
    "pot_shuffle": "off"
}

DEFAULT_ITEM_HANDLING = {
    "pool": "normal",
    "functionality": "normal",
}


def handle_crystals_requirements(
        source, target):  # target here is in settings.crystals
    crystals = {}
    for key, value in DEFAULT_CRYSTAL_HANDLING.items():
        crystals[key] = source[f"""randomizer.${key}_open"""] if source.get(
            f"""randomizer.${key}_open""", None) else value
    target['crystals'] = crystals


def handle_enemizer_params(source, target):
    enemizer = {}
    for key, value in DEFAULT_ENEMIZER_HANDLING.items():
        enemizer[key] = source[f"""randomizer.${key}"""] if source.get(
            f"""randomizer.${key}""", None) else value
    target['enemizer'] = enemizer


def handle_generic(source, target):
    for key, value in DEFAULTS_GENERIC.items():
        target[key] = source[f"""randomizer.${key}"""] if source.get(
            f"""randomizer.${key}""", None) else value


def handle_glitches_requirement(source, target):
    target["glitches"] = source["randomizer.glitches_required"] if source.get(
        "randomizer.glitches_required", None) else "none"


def handle_item_params(source, target):
    item = {}
    for key, value in DEFAULT_ITEM_HANDLING.items():
        item[key] = source[f"""randomizer.item_${key}"""] if source.get(
            f"""randomizer.item_${key}""", None) else value
    target["item"] = item


def handle_world_state(source, target):
    target["mode"] = source["randomizer.world_state"] if source.get(
        "randomizer.world_state", None) else "open"


def handle_randomizer_params(source, target):
    handle_crystals_requirements(source, target)
    handle_enemizer_params(source, target)
    handle_generic(source, target)
    handle_glitches_requirement(source, target)
    handle_item_params(source, target)
    handle_world_state(source, target)
