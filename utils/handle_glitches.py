def handle_glitches(source, target):
    if not target.get("custom", None):
        target["custom"] = {}
    target["custom"].update(source["vt.custom.glitches"] if source.get(
        "vt.custom.glitches") else DEFAULT_GLITCH_SETTINGS)


DEFAULT_GLITCH_SETTINGS = {
    "canBootsClip": False,
    "canBunnyRevive": False,
    "canBunnySurf": False,
    "canDungeonRevive": False,
    "canFakeFlipper": False,
    "canMirrorClip": False,
    "canMirrorWrap": False,
    "canTransitionWrapped": False,
    "canOneFrameClipOW": False,
    "canOneFrameClipUW": False,
    "canOWYBA": False,
    "canSuperBunny": False,
    "canSuperSpeed": False,
    "canWaterWalk": False
}
