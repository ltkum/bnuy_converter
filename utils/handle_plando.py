def handle_locations(source, target):
    target["l"] = source["vt.custom.locations"] if source.get(
        "vt.custom.locations", None) else {}
