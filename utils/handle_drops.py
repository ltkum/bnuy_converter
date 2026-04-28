def handle_prize_drops(source, target):  # drops, source is settings

    target["drops"] = source["vt.custom.prizepacks"] if source.get(
        "vt.custom.prizepacks", None) else DEFAULT_PRIZE_PACKS


def handle_prize_packs(source,
                       target):  # custom # drop target is settings.custom
    drop = {
        "count":
        source["vt.custom.drops"]
        if source.get("vt.custom.drops", None) else DEFAULT_PRIZE_DROPS
    }
    target["drop"] = drop
    target["customPrizePacks"] = True if source.get("vt.custom.drops",
                                                    None) else False


def handle_prizes(source, target):
    if not target.get("custom", None):
        target["custom"] = {}
    handle_prize_drops(source, target)
    handle_prize_packs(source, target["custom"])


DEFAULT_PRIZE_DROPS = {
    "Bee": 0,
    "BeeGood": 0,
    "Heart": 12,
    "RupeeGreen": 9,
    "RupeeBlue": 7,
    "RupeeRed": 6,
    "BombRefill1": 7,
    "BombRefill4": 1,
    "BombRefill8": 2,
    "MagicRefillSmall": 6,
    "MagicRefillFull": 3,
    "ArrowRefill5": 5,
    "ArrowRefill10": 3,
    "Fairy": 1
}
DEFAULT_PRIZE_PACKS = {
    "0": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "1": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "2": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "3": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "4": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "5": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "6": [
        "auto_fill", "auto_fill", "auto_fill", "auto_fill", "auto_fill",
        "auto_fill", "auto_fill", "auto_fill"
    ],
    "pull": ["auto_fill", "auto_fill", "auto_fill"],
    "crab": ["auto_fill", "auto_fill"],
    "stun": ["auto_fill"],
    "fish": ["auto_fill"]
}
