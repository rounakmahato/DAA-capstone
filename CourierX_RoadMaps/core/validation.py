"""Input validation utilities."""
def validate_data(parcels: list[dict], locations: list[dict]):
    errors = []
    ids = [str(p.get("parcel_id", "")).strip() for p in parcels]
    if any(not x for x in ids): errors.append("Every parcel needs a Parcel ID.")
    if len(ids) != len(set(ids)): errors.append("Parcel IDs must be unique.")
    loc_ids = [str(x.get("location_id", "")).strip() for x in locations]
    if len(loc_ids) != len(set(loc_ids)): errors.append("Location IDs must be unique.")
    known = set(loc_ids)
    for p in parcels:
        if str(p.get("destination_id", "")) not in known:
            errors.append(f"Parcel {p.get('parcel_id')} references unknown destination.")
        try:
            if float(p["weight"]) < 0 or float(p["volume"]) < 0:
                errors.append(f"Parcel {p.get('parcel_id')} has negative weight/volume.")
        except (KeyError, TypeError, ValueError):
            errors.append(f"Parcel {p.get('parcel_id')} has invalid weight/volume.")
    for loc in locations:
        try:
            lat, lon = float(loc["latitude"]), float(loc["longitude"])
            if not -90 <= lat <= 90 or not -180 <= lon <= 180:
                errors.append(f"Location {loc.get('location_id')} has invalid coordinates.")
        except (KeyError, TypeError, ValueError):
            errors.append(f"Location {loc.get('location_id')} has invalid coordinates.")
    return errors
