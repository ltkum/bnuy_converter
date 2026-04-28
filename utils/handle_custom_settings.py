def handle_custom_settings(source, target):
    if not target.get("custom", None):
        target["custom"] = {}
    settings = DEFAULT_SETTINGS
    if source.get("vt.custom.settings", None):
        settings.update(source["vt.custom.settings"])
    target["custom"].update(settings)


DEFAULT_SETTINGS = {
    "item.Goal.Required": "",
    "item.require.Lamp": False,
    "item.value.BlueClock": "",
    "item.value.GreenClock": "",
    "item.value.RedClock": "",
    "item.value.Rupoor": "",
    "prize.crossWorld": True,
    "prize.shuffleCrystals": True,
    "prize.shufflePendants": True,
    "region.bossNormalLocation": True,
    "region.wildBigKeys": False,
    "region.wildCompasses": False,
    "region.wildKeys": False,
    "region.wildMaps": False,
    "rom.dungeonCount": "off",
    "rom.freeItemMenu": False,
    "rom.freeItemText": False,
    "rom.mapOnPickup": False,
    "rom.timerMode": "off",
    "rom.timerStart": "",
    "rom.rupeeBow": False,
    "rom.genericKeys": False,
    "rom.logicMode": "NoGlitches",
    "spoil.BootsLocation": False
}
