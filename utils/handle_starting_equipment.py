from enum import Enum

# items which simply adds up
numerated_items = [
    "ProgressiveArmor",
    "ProgressiveSword",
    "ProgressiveShield",
    "ProgressiveBow",
    "ProgressiveGlove",
    "BossHeartContainer",
    "Rupees",
]

#items which have a special state
state_items = [
    "Ocarina",
    "Bottle1",
    "Bottle2",
    "Bottle3",
    "Bottle4",
    "Boomerang",
]


def handle_starting_equipment(source, target):
    eq = []
    if not source.get("vt.custom.equipment", None):
        eq = ["BossHeartContainer" for x in range(3)]
    else:
        for key, value in source["vt.custom.equipment"].items():
            # if the value is 0 or false, we do not start with the item
            if value:
                if key in state_items:
                    eq.extend(convert_state(key, value))
                elif key in numerated_items:
                    eq.extend([key for x in range(value)])
                else:
                    eq.append(key)
    target["eq"] = eq


def convert_state(key: str, value: int):
    if key == "Ocarina":
        return [FluteConversion(value).name]
    elif key == "Bottle1" or key == "Bottle2" or key == "Bottle3" or key == "Bottle4":
        return [BottleConversion(value).name]
    else:
        if value == 3:
            return [
                BoomerangConversion.Boomerang.name,
                BoomerangConversion.RedBoomerang.name
            ]
        return [BoomerangConversion(value).name]


class BottleConversion(Enum):
    Bottle = 1
    BottleWithRedPotion = 2
    BottleWithGreenPotion = 3
    BottleWithBluePotion = 4
    BottleWithBee = 5
    BottleWithFairy = 6
    BottleWithGoldBee = 7


class BoomerangConversion(Enum):
    Boomerang = 1
    RedBoomerang = 2


class FluteConversion(Enum):
    OcarinaInactive = 1
    OcarinaActive = 2
