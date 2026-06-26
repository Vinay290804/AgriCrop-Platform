from hashlib import sha256


DISTRICT_CENTERS = {
    "hyderabad": (17.3850, 78.4867),
    "rangareddy": (17.4933, 78.4011),
    "warangal": (17.9689, 79.5941),
    "karimnagar": (18.4386, 79.1288),
    "nizamabad": (18.6725, 78.0941),
    "khammam": (17.2473, 80.1514),
    "medak": (18.0453, 78.2608),
}


def resolve_location(mandal="", village="", district="", country="India"):
    """Create a stable demo coordinate from administrative location fields."""
    center = DISTRICT_CENTERS.get(str(district).strip().lower(), (17.3850, 78.4867))
    seed = sha256(f"{village}|{mandal}|{district}|{country}".encode("utf-8")).digest()
    lat_offset = ((seed[0] / 255) - 0.5) * 0.12
    lng_offset = ((seed[1] / 255) - 0.5) * 0.12
    latitude = round(center[0] + lat_offset, 6)
    longitude = round(center[1] + lng_offset, 6)
    return latitude, longitude
